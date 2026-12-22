#!/usr/bin/env python3
"""Tests for plan-rr (wait rule, difficulty tags, personal spare line) and codex-usage.py --gate (2026-11-24, AT-3455).

Runs against a fake HOME with a stub router, a stub codex-usage and a fake `codex app-server`; no account, key or network is touched.
Run: python3 -m unittest tools/plan-router/test_plan_rr.py   (from the agents-config root)
"""
import json, os, stat, subprocess, sys, tempfile, textwrap, time, unittest, datetime as dt
from pathlib import Path

HERE = Path(__file__).resolve().parent
RR = HERE / 'plan-rr.py'
USAGE = HERE / 'codex-usage.py'
NON_PERSONAL = ('vals-codex,stanford-codex,stanford-claude,vals-claude-opus,pi:stanford-stair-bm,pi:koyejolab-openai-bm,'
                'native:cursor,native:grok,pi:vals-openai-bm,pi:allen-google-veribench,personal-agy')  # agy is a tier-0 lane since AT-4191


def iso(offset_seconds):
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=offset_seconds)).isoformat()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name)
        (self.home / '.local/lib/plan-router').mkdir(parents=True)
        (self.home / '.local/bin').mkdir(parents=True)
        (self.home / '.local/state/plan-router').mkdir(parents=True)
        (self.home / '.local/lib/plan-router/router.py').write_text(textwrap.dedent('''
            import json, sys
            a = sys.argv
            if 'run' in a:
                print(json.dumps({"plan": a[a.index('--plan') + 1], "status": "completed"}))
            elif 'refresh' in a:
                pass
        '''))
        self.prompt = self.home / 'job.md'; self.prompt.write_text('Reply ok.')
        self.ws = self.home / 'ws'; self.ws.mkdir()
        self.set_codex_usage({})

    def tearDown(self):
        self.tmp.cleanup()

    def set_codex_usage(self, used):
        """used: {'personal-codex': 10, ...} percent used of the weekly window; resets in two days."""
        script = textwrap.dedent('''
            import json, sys, time
            home = sys.argv[sys.argv.index('--home') + 1]
            used = %r
            name = {'.codex': 'personal-codex', '.codex-stanford': 'stanford-codex', '.codex-vals-skampere1': 'vals-codex'}[home.rstrip('/').split('/')[-1]]
            u = used.get(name, 1)
            print(json.dumps({"account": "x", "plan": "pro", "credits": {"hasCredits": False}, "ordinaryUsageAllowed": u < 100,
                              "rateLimitReachedType": None if u < 100 else "rate_limit_reached", "observed_at": "now",
                              "primary": {"usedPercent": u, "windowDurationMins": 10080, "resetsAt": time.time() + 172800}}))
        ''') % (used,)
        p = self.home / '.local/bin/codex-usage.py'; p.write_text(script)

    def observe_claude(self, plan, utilization, blocked_in=None):
        path = self.home / '.local/state/plan-router/observations.json'
        obs = json.loads(path.read_text()) if path.exists() else {}
        item = {'status': 'allowed', 'utilization': utilization, 'resets_at': iso(blocked_in or 3600),
                'blocked_until': iso(blocked_in) if blocked_in else None}
        obs.setdefault(plan, {}).setdefault('limit_events', {})['five_hour'] = item
        path.write_text(json.dumps(obs))

    def rr(self, *args, skip=NON_PERSONAL):
        env = dict(os.environ, HOME=str(self.home))
        cmd = [sys.executable, str(RR), '--prompt-file', str(self.prompt), '--workspace', str(self.ws), '--skip', skip, *args]
        return subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=60)


class CopilotRoute(Base):
    def setUp(self):
        super().setUp()
        self.client = self.home / '.local/bin/copilot-rr'
        self.client.write_text('#!/bin/sh\necho received\n')
        self.client.chmod(0o700)

    def test_answer_logged(self):
        r = self.rr('--no-keys', '--difficulty', 'light')
        self.assertEqual((r.returncode, r.stdout.strip()), (0, 'received'), r.stderr)
        state = json.loads((self.home / '.local/state/plan-router/rotation.json').read_text())
        self.assertEqual(state['github-copilot']['n'], 1)
        order = self.rr('--order', '--no-keys', '--difficulty', 'light', skip='').stdout
        self.assertLess(order.index('native:cursor'), order.index('github-copilot'))

    def test_no_ineligible_job(self):
        for opts in (['--experiment'], ['--writing'], ['--difficulty', 'heavy'],
                     ['--vals-only'], ['--workspace', str(self.home / 'vb-priv-bmg')]):
            self.assertNotIn('github-copilot', self.rr('--order', *opts).stdout)

    def test_missing_quota_or_skip_on_standalone_mac(self):
        (self.home / '.local/lib/plan-router/router.py').unlink()
        self.assertEqual(self.rr('--no-keys', skip='github-copilot').returncode, 3)
        self.client.write_text('#!/bin/sh\nexit 3\n')
        self.assertEqual(self.rr('--no-keys').returncode, 3)
        self.assertFalse((self.home / '.local/state/plan-router/rotation.json').exists())


class WaitRule(Base):
    def test_medium_waits_for_a_lane_back_within_3_hours(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=1800)
        r = self.rr()
        self.assertEqual(r.returncode, 5, r.stderr)
        self.assertIn('WAIT until', r.stderr)
        self.assertIn('vals-claude-opus', r.stderr)
        self.assertTrue(list((self.home / '.local/state/plan-router/queue').glob('*.json')))

    def test_medium_uses_personal_when_nothing_returns_within_3_hours(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=5 * 3600)
        r = self.rr()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran personal-codex', r.stderr)

    def test_urgent_goes_personal_at_once(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=1800)
        r = self.rr('--urgent')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran personal-codex', r.stderr)

    def test_resume_before_time_stays_queued(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=1800)
        self.rr()
        qid = next((self.home / '.local/state/plan-router/queue').glob('*.json')).stem
        env = dict(os.environ, HOME=str(self.home))
        r = subprocess.run([sys.executable, str(RR), '--resume', qid], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 5, r.stderr)
        self.assertIn('still queued', r.stderr)


class KeyProject(Base):
    """AT-4126: key-project jobs never sit in the exit-5 WAIT."""

    def test_key_project_goes_to_the_next_lane_at_once(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=1800)
        r = self.rr('--key-project')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran personal-codex', r.stderr)
        self.assertFalse(list((self.home / '.local/state/plan-router/queue').glob('*.json')))

    def test_heavy_key_project_runs_too(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=1800)
        r = self.rr('--key-project', '--difficulty', 'heavy')
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_wait_flag_sleeps_then_runs_the_queued_job(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=3)
        r = self.rr('--wait')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('WAIT until', r.stderr)
        self.assertIn('ran personal-codex', r.stderr)


class Difficulty(Base):
    def test_light_never_uses_personal(self):
        r = self.rr('--difficulty', 'light', skip=NON_PERSONAL + ',personal-agy')
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertNotIn('ran personal', r.stderr)

    def test_light_order_starts_with_small_lanes(self):
        env = dict(os.environ, HOME=str(self.home))
        r = subprocess.run([sys.executable, str(RR), '--order', '--difficulty', 'light'], capture_output=True, text=True, env=env)
        lines = r.stdout.splitlines()[2:]
        self.assertTrue(lines[0].startswith('native:cursor'))
        self.assertFalse(any(l.startswith(('personal-codex', 'personal-claude')) for l in lines))

    def test_heavy_order_includes_cursor_and_grok_but_not_the_small_keys(self):
        env = dict(os.environ, HOME=str(self.home))
        r = subprocess.run([sys.executable, str(RR), '--order', '--difficulty', 'heavy'], capture_output=True, text=True, env=env)
        names = [l.split()[0] for l in r.stdout.splitlines()[2:]]
        self.assertIn('native:cursor', names)
        self.assertIn('native:grok', names)
        self.assertNotIn('pi:koyejolab-openai-bm', names)
        self.assertLess(names.index('stanford-claude'), names.index('native:cursor'))
        self.assertLess(names.index('native:grok'), names.index('personal-codex'))

    def test_heavy_without_urgent_does_not_use_personal(self):
        r = self.rr('--difficulty', 'heavy', skip=NON_PERSONAL + ',personal-agy')
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertNotIn('ran personal', r.stderr)

    def test_heavy_waits_for_the_first_strong_lane_back_even_beyond_3_hours(self):
        self.observe_claude('stanford-claude', 0.9, blocked_in=5 * 3600)
        r = self.rr('--difficulty', 'heavy')
        self.assertEqual(r.returncode, 5, r.stderr)
        self.assertIn('stanford-claude', r.stderr)

    def test_heavy_urgent_may_use_personal(self):
        r = self.rr('--difficulty', 'heavy', '--urgent')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran personal-codex', r.stderr)

    def test_medium_skips_a_personal_lane_that_is_half_used(self):
        self.set_codex_usage({'personal-codex': 60})
        self.observe_claude('personal-claude', 0.2)
        r = self.rr()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('skipped personal-codex', r.stderr)
        self.assertIn('ran personal-claude', r.stderr)


class Agy(Base):
    SKIP_ALL_BUT_AGY = NON_PERSONAL.replace(',personal-agy', '') + ',personal-codex,personal-claude'

    def test_every_order_has_agy_in_the_rotation_before_personal_and_keys(self):
        env = dict(os.environ, HOME=str(self.home))
        for d in ('light', 'medium', 'heavy'):
            r = subprocess.run([sys.executable, str(RR), '--order', '--difficulty', d], capture_output=True, text=True, env=env)
            names = [l.split()[0] for l in r.stdout.splitlines()[2:]]
            self.assertIn('personal-agy', names, d)
            if 'personal-codex' in names: self.assertLess(names.index('personal-agy'), names.index('personal-codex'), d)
            self.assertLess(names.index('personal-agy'), max(i for i, n in enumerate(names) if n.startswith('pi:')), d)

    def test_plain_prompt_is_not_refused_for_lacking_a_voice_header(self):
        r = self.rr('--difficulty', 'light', skip=self.SKIP_ALL_BUT_AGY)
        self.assertNotIn('MY VOICE', r.stderr)
        self.assertNotIn('skipped personal-agy heavy', r.stderr)

    def test_heavy_without_urgent_uses_agy_in_the_rotation_never_personal(self):
        r = self.rr('--difficulty', 'heavy', skip=NON_PERSONAL.replace(',personal-agy', ''))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran personal-agy', r.stderr)
        self.assertNotIn('ran personal-codex', r.stderr)

    def test_heavy_without_urgent_skips_personal_when_agy_is_out(self):
        r = self.rr('--difficulty', 'heavy')
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn('skipped personal-codex', r.stderr)

    def test_daily_cap_of_10_stops_agy(self):
        log = self.home / '.local/state/plan-router/agy-log.jsonl'
        log.write_text(''.join(json.dumps({'day': dt.date.today().isoformat(), 'model': 'x'}) + '\n' for _ in range(10)))
        r = self.rr('--difficulty', 'light', skip=self.SKIP_ALL_BUT_AGY)
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn('daily cap of 10', r.stderr)


def fake_codex(home, used):
    """A fake `codex app-server --stdio` that answers account/read and account/rateLimits/read."""
    bin_dir = home / 'fakebin'; bin_dir.mkdir()
    exe = bin_dir / 'codex'
    exe.write_text('#!/usr/bin/env python3\n' + textwrap.dedent('''
        import json, sys, time
        for line in sys.stdin:
            m = json.loads(line)
            if m.get('method') == 'initialize':
                print(json.dumps({'id': m['id'], 'result': {}}), flush=True)
            elif m.get('method') == 'account/read':
                print(json.dumps({'id': m['id'], 'result': {'account': {'type': 'chatgpt', 'email': 'me@example.com', 'planType': 'pro'}}}), flush=True)
            elif m.get('method') == 'account/rateLimits/read':
                row = {'usedPercent': %d, 'windowDurationMins': 10080, 'resetsAt': time.time() + 86400}
                print(json.dumps({'id': m['id'], 'result': {'ordinaryUsageAllowed': True, 'rateLimitsByLimitId': {'codex': {
                    'primary': row, 'credits': {'hasCredits': False, 'unlimited': False, 'balance': '0'}, 'rateLimitReachedType': None}}}}), flush=True)
    ''') % used)
    exe.chmod(exe.stat().st_mode | stat.S_IEXEC)
    return bin_dir


class GateScript(unittest.TestCase):
    def run_gate(self, used, expect='me@example.com'):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t); bin_dir = fake_codex(t, used)
            env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ['PATH'])
            return subprocess.run([sys.executable, str(USAGE), '--home', str(t), '--gate', '80', '--expect', expect], capture_output=True, text=True, env=env, timeout=40)

    def test_under_reserve_passes_with_the_login_line_the_router_looks_for(self):
        r = self.run_gate(40)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('Logged in using ChatGPT', r.stdout)

    def test_at_or_over_80_percent_is_blocked(self):
        for used in (80, 100):
            r = self.run_gate(used)
            self.assertEqual(r.returncode, 1)
            self.assertIn('reserve', r.stderr)

    def test_wrong_account_is_blocked(self):
        r = self.run_gate(10, expect='other@example.com')
        self.assertEqual(r.returncode, 1)
        self.assertIn('unexpected account', r.stderr)


ALL_LANES = ('vals-codex,vals-claude-opus,stanford-codex,stanford-claude,pi:stanford-stair-bm,pi:koyejolab-openai-bm,native:cursor,native:grok,'
             'pi:vals-openai-bm,personal-codex,personal-claude,pi:allen-google-veribench,personal-agy').split(',')


def only(*lanes):
    """A --skip list that leaves just these lanes eligible."""
    return ','.join(l for l in ALL_LANES if l not in lanes)


class LaneFailureAndPaidKeys(Base):
    """AT-4112: a failing lane is recorded and skipped, and failover never reaches a pay-per-call key unless --allow-paid."""

    def fail_lanes(self, *failing):
        (self.home / '.local/lib/plan-router/router.py').write_text(textwrap.dedent("""
            import json, sys
            a = sys.argv
            if 'run' in a:
                plan = a[a.index('--plan') + 1]
                if plan in %r:
                    print('login expired for ' + plan, file=sys.stderr); sys.exit(1)
                print(json.dumps({"plan": plan, "status": "completed"}))
        """ % (list(failing),)))

    def fake_bin(self, name, body):
        d = self.home / 'fakebin'; d.mkdir(exist_ok=True)
        p = d / name; p.write_text('#!/bin/sh\n' + body); p.chmod(0o755)
        return d

    def rr_env(self, *args, skip, extra_path=None):
        env = dict(os.environ, HOME=str(self.home))
        if extra_path: env['PATH'] = str(extra_path) + os.pathsep + env['PATH']
        cmd = [sys.executable, str(RR), '--prompt-file', str(self.prompt), '--workspace', str(self.ws), '--skip', skip, *args]
        return subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=60)

    def failures(self):
        f = self.home / '.local/state/plan-router/lane-failures.jsonl'
        return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []

    def test_failing_lane_is_recorded_and_the_next_lane_runs(self):
        self.fail_lanes('vals-codex')
        r = self.rr(skip=only('vals-codex', 'stanford-codex'))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('lane failed vals-codex', r.stderr)
        self.assertIn('ran stanford-codex', r.stderr)
        self.assertEqual([f['plan'] for f in self.failures()], ['vals-codex'])

    def test_every_lane_failing_exits_3_and_lists_them(self):
        self.fail_lanes('vals-codex', 'stanford-codex')
        r = self.rr(skip=only('vals-codex', 'stanford-codex'))
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn('no route ran', r.stderr)
        self.assertIn('vals-codex', r.stderr.split('no route ran')[1])
        self.assertIn('stanford-codex', r.stderr.split('no route ran')[1])

    def test_failing_stair_pi_lane_does_not_stop_the_run(self):
        bin_dir = self.fake_bin('pi', 'echo pi-answer')
        (self.home / '.local/bin/stair-bm-run').write_text('#!/bin/sh\necho "stair key rejected" >&2\nexit 1\n')
        (self.home / '.local/bin/stair-bm-run').chmod(0o755)
        r = self.rr_env('--allow-paid', skip=only('pi:stanford-stair-bm', 'pi:allen-google-veribench'), extra_path=bin_dir)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('lane failed pi:stanford-stair-bm', r.stderr)
        self.assertIn('ran pi:allen-google-veribench', r.stderr)

    def test_pay_per_call_keys_are_skipped_by_default(self):
        marker = self.home / 'pi-called'
        bin_dir = self.fake_bin('pi', 'touch %s\necho pi-answer' % marker)
        self.fail_lanes('vals-codex')
        r = self.rr_env(skip=only('vals-codex', 'pi:stanford-stair-bm', 'pi:allen-google-veribench'), extra_path=bin_dir)
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertIn('needs --allow-paid', r.stderr)
        self.assertFalse(marker.exists(), 'a pay-per-call key was used without --allow-paid')
        self.assertNotIn('ran pi:', r.stderr)

    def test_pay_per_call_key_runs_only_with_allow_paid(self):
        marker = self.home / 'pi-called'
        bin_dir = self.fake_bin('pi', 'touch %s\necho pi-answer' % marker)
        self.fail_lanes('vals-codex')
        r = self.rr_env('--allow-paid', skip=only('vals-codex', 'pi:allen-google-veribench'), extra_path=bin_dir)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran pi:allen-google-veribench', r.stderr)
        self.assertTrue(marker.exists())

    def test_hung_stair_call_times_out_and_counts_as_a_failure(self):
        (self.home / '.local/bin/stair-bm-run').write_text('#!/bin/sh\nsleep 30\n')
        (self.home / '.local/bin/stair-bm-run').chmod(0o755)
        bin_dir = self.fake_bin('pi', 'echo pi-answer')
        env = dict(os.environ, HOME=str(self.home), PLAN_RR_STAIR_TIMEOUT='1', PATH=str(bin_dir) + os.pathsep + os.environ['PATH'])
        cmd = [sys.executable, str(RR), '--prompt-file', str(self.prompt), '--workspace', str(self.ws), '--allow-paid',
               '--skip', only('pi:stanford-stair-bm', 'pi:allen-google-veribench')]
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('lane failed pi:stanford-stair-bm', r.stderr)
        self.assertIn('timeout', r.stderr)
        self.assertIn('ran pi:allen-google-veribench', r.stderr)

    def test_stale_reading_is_re_read_then_the_lane_runs(self):
        marker = self.home / 'refreshed'
        (self.home / '.local/lib/plan-router/router.py').write_text(textwrap.dedent("""
            import json, sys, pathlib
            a = sys.argv; m = pathlib.Path(%r)
            if 'refresh' in a: m.write_text('1')
            elif 'run' in a:
                plan = a[a.index('--plan') + 1]
                if plan == 'vals-codex' and not m.exists():
                    print(json.dumps({'plan': plan, 'skipped': 'weekly quota unknown or stale'}), file=sys.stderr); sys.exit(0)
                print(json.dumps({'plan': plan, 'status': 'completed'}))
        """ % str(marker)))
        r = self.rr(skip=only('vals-codex', 'stanford-codex'))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('re-reading vals-codex', r.stderr)
        self.assertIn('ran vals-codex', r.stderr)

    def test_stale_reading_that_stays_stale_is_skipped_never_paid(self):
        marker = self.home / 'pi-called'
        bin_dir = self.fake_bin('pi', 'touch %s\necho pi-answer' % marker)
        (self.home / '.local/lib/plan-router/router.py').write_text(textwrap.dedent("""
            import json, sys
            a = sys.argv
            if 'run' in a:
                print(json.dumps({'plan': a[a.index('--plan') + 1], 'skipped': 'weekly quota unknown or stale'}), file=sys.stderr)
        """))
        r = self.rr_env(skip=only('vals-codex', 'pi:allen-google-veribench'), extra_path=bin_dir)
        self.assertEqual(r.returncode, 3, r.stderr)
        self.assertFalse(marker.exists())

    def test_order_marks_the_paid_lanes(self):
        env = dict(os.environ, HOME=str(self.home))
        r = subprocess.run([sys.executable, str(RR), '--order'], capture_output=True, text=True, env=env)
        paid = [l for l in r.stdout.splitlines() if l.startswith('pi:') and not l.startswith(('pi:koyejolab', 'pi:vals'))]
        self.assertTrue(paid)
        self.assertTrue(all('needs --allow-paid' in l for l in paid), paid)
        r = subprocess.run([sys.executable, str(RR), '--order', '--allow-paid'], capture_output=True, text=True, env=env)
        self.assertNotIn('needs --allow-paid', r.stdout)
        r = subprocess.run([sys.executable, str(RR), '--order'], capture_output=True, text=True, env=env)
        self.assertNotIn('pi:koyejolab-openai-bm gpt-6.1-sol (pay', r.stdout)  # approved by Brando 2026-12-16 13:19

    def test_queued_job_keeps_allow_paid_on_resume(self):
        self.observe_claude('vals-claude-opus', 0.85, blocked_in=1800)
        r = self.rr('--allow-paid')
        self.assertEqual(r.returncode, 5, r.stderr)
        rec = json.loads(next((self.home / '.local/state/plan-router/queue').glob('*.json')).read_text())
        self.assertTrue(rec['allow_paid'])


class Rotation(LaneFailureAndPaidKeys):
    """AT-4191: per-request rotation across the included-plan lanes, personal last, keys after."""
    TIER0 = ('vals-codex', 'stanford-codex', 'stanford-claude')

    def rot_log(self):
        f = self.home / '.local/state/plan-router/rotation-log.jsonl'
        return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []

    def test_consecutive_requests_rotate_across_the_lanes(self):
        ran = []
        for _ in range(6):
            r = self.rr('--urgent', skip=only(*self.TIER0, 'personal-codex', 'personal-claude'))
            self.assertEqual(r.returncode, 0, r.stderr)
            ran.append(next(l.split()[2] for l in r.stderr.splitlines() if l.startswith('plan-rr: ran')))
        self.assertEqual(ran[:3], list(self.TIER0))
        self.assertEqual(ran[3:], list(self.TIER0))
        self.assertEqual([x['plan'] for x in self.rot_log()], ran)

    def test_personal_lanes_stay_last_even_when_urgent(self):
        for _ in range(4):
            r = self.rr('--urgent', skip=only(*self.TIER0, 'personal-codex', 'personal-claude'))
            self.assertNotIn('ran personal', r.stderr)

    def test_a_gated_lane_is_passed_over_and_the_rotation_goes_on(self):
        self.observe_claude('stanford-claude', 0.95, blocked_in=7200)
        r = self.rr('--urgent', skip=only(*self.TIER0))
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_vals_only_keeps_a_job_on_the_vals_lanes(self):
        env = dict(os.environ, HOME=str(self.home))
        r = subprocess.run([sys.executable, str(RR), '--order', '--vals-only'], capture_output=True, text=True, env=env)
        names = [l.split()[0] for l in r.stdout.splitlines()[2:]]
        self.assertTrue(names and all(n.startswith('vals-') or n == 'pi:vals-openai-bm' for n in names), names)

    def test_approved_keys_follow_the_plan_lanes_without_allow_paid(self):
        marker = self.home / 'pi-called'
        bin_dir = self.fake_bin('pi', 'touch %s\necho pi-answer' % marker)
        self.fail_lanes('vals-codex')
        r = self.rr_env(skip=only('vals-codex', 'pi:koyejolab-openai-bm', 'pi:vals-openai-bm'), extra_path=bin_dir)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('ran pi:koyejolab-openai-bm', r.stderr)
        self.assertTrue(marker.exists())
        spend = subprocess.run([sys.executable, str(RR), '--spend'], capture_output=True, text=True, env=dict(os.environ, HOME=str(self.home)))
        self.assertIn('pi:koyejolab-openai-bm jobs 1', spend.stdout)

    def test_no_keys_flag_skips_every_key(self):
        bin_dir = self.fake_bin('pi', 'echo pi-answer')
        self.fail_lanes('vals-codex')
        r = self.rr_env('--no-keys', skip=only('vals-codex', 'pi:koyejolab-openai-bm'), extra_path=bin_dir)
        self.assertEqual(r.returncode, 3, r.stderr)


if __name__ == '__main__':
    unittest.main()
