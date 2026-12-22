#!/usr/bin/env python3
"""plan-rr: run one bounded job on Brando's own AI accounts via the plan router, in priority order (2026-11-23, AT-3397; was round robin 2026-11-21).
Order 2026-11-24 (AT-3448, Brando 09:58): vals-codex, vals-claude-opus, stanford-codex, stanford-claude, STAIR Claude, Sundial (writing only), Koyejo lab key, Cursor, Grok, then Vals key, STAIR/Stanford gateway sol, personal Codex, personal Claude, Allen, Google plan last. Was (Brando, Nov 23 17:25: "always start with vals and stanford first before my personal accounts"): Vals and Stanford routes, then personal Codex and Claude, then Cursor/Grok, Allen's key, and the Google plan last. A route is skipped only when gated, off, or low (router gate, 20% left).
Flags: --experiment (marks a real experiment run; the Google plan stays eligible, Brando 2026-11-25 09:45), --order (print the order and exit).
2026-11-24 (AT-3455; Brando 10:25 "we should be using vals or rotating better, look my personal codex is so low already" and 11:09 "balance btw that percentage and difficulty of task"):
--difficulty light|medium|heavy (default medium) and --urgent.
  light: small lanes first (Cursor, Grok, keys, Stanford gateway), then Vals and Stanford; never a personal lane.
  medium: the order above. A personal lane only when no Vals or Stanford lane returns within 3 hours (or --urgent), and not once that personal lane is 50% used (unless --urgent).
  heavy: Vals and Stanford lanes (Codex, Claude, STAIR Claude), then Cursor and Grok (Brando 11:28: heavy is allowed there, native CLIs, light quota use, 80% reserve); a personal lane only with --urgent.
A job that would fall to a personal lane while a Vals or Stanford lane returns in time is queued, not run: exit 5, a line "plan-rr: WAIT until <time> for <lane>", and a queue file. `plan-rr --queue` lists the queue, `plan-rr --resume <id>` runs it again (--force skips the wait). Exit 3 = no route.
The router itself gates both personal lanes at 80% used (reads the account's own usage before each launch).
Use: plan-rr --prompt-file /abs/job.md --workspace /abs/dir [--skip personal-agy,...] [--difficulty light|medium|heavy] [--urgent]
Prompts go to every account as plain precise prompts (Brando 2026-11-24 11:31: no 'MY VOICE REQUEST' header or voice text to agy, Cursor or Grok; no timing tricks).
Google plan (agy): last in the order; any job may use it, real experiment runs and heavy jobs included (Brando 2026-11-25 09:45); at most 10 a day (my cap, not his). Skips gated or limited plans, moves to the next.
2026-12-14 (AT-4112; Brando: no extra charges, key projects never stall):
  A lane that fails (non-zero exit, empty answer, timeout) is recorded in ~/.local/state/plan-router/lane-failures.jsonl, skipped, and the next eligible lane is tried; plan-rr exits only when a lane answers or none is left (exit 3, with the failed lanes listed).
  Pay-per-call Pi keys (every `pi:` lane: Vals, Koyejo, STAIR bm, Allen) run only with --allow-paid, default off. Without it they are skipped, so a failover never reaches a key that bills per call.
2026-12-14 (AT-4126; Nora's review of d33914b, Brando: key projects never stall):
  --key-project (vb, vb-priv, corr vs ce, anarres jobs) implies --urgent: the job never queues in the exit-5 WAIT, it takes the next lane with included usage at once. --wait sleeps until the WAIT time and runs the job itself instead of exiting 5.
  Heavy jobs end on the Google plan (personal-agy, last): a personal lane that heavy jobs may not use without --urgent is skipped, not a stop, so the run reaches the Google plan before exit 3.
  A STAIR call has a 240 s limit; a timeout is a failed lane.
  A lane the router skips for a stale, unknown or missing reading is re-read once (router refresh, plus the attestation read for the Claude lanes; no prompt probe) and retried. Stale means re-read, never skip and never pay.
2026-12-16 (AT-4191; Brando 13:16 "rotating across roughly all of them per request ... they all go down roughly at the same amount", 13:19 "we can also rotate through the Koyejo keys ... the API keys from Vals too"):
  Per-request rotation instead of a fixed priority list. Tier 0 = the included-plan lanes (Vals, Stanford, Cursor, Grok, Google plan/agy incl. its orchestrator models): the lane served least recently goes first, so every request moves the rotation on and the accounts drain at about the same rate.
  Tier 1 = personal Codex and Claude, always after tier 0 (he uses them directly). Tier 2 = the Koyejo lab key and the Vals key (pay-per-call, extra lanes after the plan lanes, no --allow-paid needed; 6 small jobs a day each, spend logged per lane, see --spend). Other keys (STAIR, Stanford gateway, Allen) still need --allow-paid.
  State: ~/.local/state/plan-router/rotation.json (last served per lane) and rotation-log.jsonl (one line per answered request). --vals-only keeps a job on the Vals lanes (vb-priv, Brando Dec 7). --no-keys skips all pay-per-call lanes.
Uses configured subscriptions and explicitly bounded Pi provider routes; never buys credits beyond the approved Koyejo and Vals keys. Foreground only."""
import argparse, fcntl, hashlib, json, os, subprocess, sys, time, datetime as dt
H = os.path.expanduser('~')
COPILOT = H + '/.local/bin/copilot-rr'
ROUTER = [sys.executable, H + '/.local/lib/plan-router/router.py', '--config', H + '/.config/plan-router/config.json']
STATE_DIR = H + '/.local/state/plan-router'
QUEUE = STATE_DIR + '/queue'
ROT = [('vals-codex', None), ('vals-claude-opus', 'claude-opus-5-5'), ('stanford-codex', None), ('stanford-claude', None),
       ('pi:stanford-stair-bm', 'claude-opus-5-5'),  # STAIR Claude: Brando's TODO, key change waits for Zeyu's approval (2026-11-24)
       ('sundial', None),  # writing jobs only (--writing): a skill, not a model lane
       ('pi:koyejolab-openai-bm', 'gpt-6.1-sol'), ('native:cursor', 'grok-4.7-high'), ('native:grok', 'grok-4.7'),
       ('pi:vals-openai-bm', 'gpt-6.1-sol'), ('pi:stanford-stair-bm', 'gpt-6.1-sol'),
       ('personal-codex', None), ('personal-claude', None), ('pi:allen-google-veribench', 'gemini-4-argon'),
       ('personal-agy', 'gemini-4-argon-high'), ('personal-agy', 'gemini-4-carbon-medium'), ('personal-agy', 'claude-opus-5-5-high'), ('personal-agy', 'gemini-pro-orchestrator-argon')]
PERSONAL = ('personal-codex', 'personal-claude')
AGY_DAILY_CAP = 10  # Google-plan jobs a day (Brando 11:31: keep it to normal use)
STRONG = ('vals-codex', 'vals-claude-opus', 'stanford-codex', 'stanford-claude')  # the Vals and Stanford subscription lanes whose return time we can read
SMALL = [('native:cursor', 'grok-4.7-high'), ('native:grok', 'grok-4.7'), ('pi:koyejolab-openai-bm', 'gpt-6.1-sol'), ('pi:vals-openai-bm', 'gpt-6.1-sol'), ('pi:stanford-stair-bm', 'gpt-6.1-sol'), ('pi:allen-google-veribench', 'gemini-4-argon')]
WAIT_HOURS = 3
STAIR_TIMEOUT = int(os.environ.get('PLAN_RR_STAIR_TIMEOUT', 240))  # seconds for one stair-bm-run call (router lanes have 180 s); the env var is for tests
STALE_WORDS = ('stale', 'unknown', 'missing')  # a router skip reason with one of these means the reading is old, not that the lane is empty
CLAUDE_LANES = ('stanford-claude', 'vals-claude-opus')
FAILED = []  # (plan, model) lanes that failed in this run
PERSONAL_SPARE = 50  # medium jobs leave a personal lane alone once it is this % used (Brando 11:09: balance the share left against the job)
PI_PATH = '/dfs/scratch0/brando9/bin'
FAIL_LOG = STATE_DIR + '/lane-failures.jsonl'


APPROVED_KEYS = ('pi:koyejolab-openai-bm', 'pi:vals-openai-bm')  # Brando 2026-12-16 13:19: the Koyejo (old) key and the Vals keys join the rotation as extra lanes after the plan lanes
ROT_FILE = STATE_DIR + '/rotation.json'
ROT_LOG = STATE_DIR + '/rotation-log.jsonl'
KEY_DAILY_CAP = int(os.environ.get('PLAN_RR_KEY_DAILY_CAP', 6))
PI_LOG = STATE_DIR + '/pi-spend-log.jsonl'


def is_paid(plan):
    """True for the pay-per-call key lanes that still need --allow-paid: every Pi provider route except the approved Koyejo and Vals keys."""
    return plan.startswith('pi:') and plan not in APPROVED_KEYS


def tier(plan):
    """0 included-plan lanes, 1 personal Codex/Claude, 2 pay-per-call keys."""
    if plan in PERSONAL: return 1
    if plan.startswith('pi:'): return 2
    return 0


def load_rotation():
    try: return json.load(open(ROT_FILE))
    except Exception: return {}


def note_served(plan, model, a):
    """Record that a lane answered: moves the rotation on (last served per lane) and appends one line to rotation-log.jsonl."""
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(ROT_FILE + '.lock', 'a') as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            rot = load_rotation()
            rec = rot.get(plan) or {}
            rot[plan] = {'last': time.time(), 'n': rec.get('n', 0) + 1, 'model': model}
            json.dump(rot, open(ROT_FILE + '.tmp', 'w')); os.replace(ROT_FILE + '.tmp', ROT_FILE)
        open(ROT_LOG, 'a').write(json.dumps({'at': dt.datetime.now().isoformat(timespec='seconds'), 'plan': plan, 'model': model, 'difficulty': a.difficulty,
                                             'key_project': a.key_project, 'urgent': a.urgent}) + '\n')
    except OSError: pass


def arrange(lst, vals_only=False, no_keys=False):
    """Rotate: tier 0 lanes by least recently served (a lane's models stay in their listed order), then personal, then the approved keys, then the other keys. Sundial stays after tier 0."""
    rot = load_rotation()
    groups = []  # (plan, [entries]) in listed order
    for x in lst:
        if groups and groups[-1][0] == x[0]: groups[-1][1].append(x)
        elif x[0] in [g[0] for g in groups]: [g for g in groups if g[0] == x[0]][0][1].append(x)
        else: groups.append((x[0], [x]))
    if vals_only: groups = [g for g in groups if g[0].startswith('vals-') or g[0] == 'pi:vals-openai-bm']
    if no_keys: groups = [g for g in groups if not g[0].startswith('pi:')]
    idx = {g[0]: i for i, g in enumerate(groups)}
    t0 = [g for g in groups if tier(g[0]) == 0 and g[0] != 'sundial']
    light = bool(lst) and lst[0] in SMALL  # light jobs keep Cursor and Grok ahead of the big Vals and Stanford lanes
    t0.sort(key=lambda g: (0 if light and g[0] in ('native:cursor', 'native:grok', 'github-copilot') else 1, (rot.get(g[0]) or {}).get('last', 0), idx[g[0]]))
    sundial = [g for g in groups if g[0] == 'sundial']
    t1 = sorted([g for g in groups if tier(g[0]) == 1], key=lambda g: ((rot.get(g[0]) or {}).get('last', 0), idx[g[0]]))
    t2 = sorted([g for g in groups if tier(g[0]) == 2], key=lambda g: (g[0] not in APPROVED_KEYS, (rot.get(g[0]) or {}).get('last', 0), idx[g[0]]))
    return [e for g in t0 + sundial + t1 + t2 for e in g[1]]


def record_failure(plan, model, why):
    """Note a failed lane (one line in lane-failures.jsonl) and say so on stderr; the caller then tries the next lane."""
    why = ' '.join(str(why).split())[:200]
    print('plan-rr: lane failed', plan, model or '', why, '- trying the next lane', file=sys.stderr)
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        open(FAIL_LOG, 'a').write(json.dumps({'at': dt.datetime.now().isoformat(timespec='seconds'), 'plan': plan, 'model': model, 'why': why}) + '\n')
    except OSError: pass
    FAILED.append((plan, model))


def order_for(difficulty, writing):
    """The lane list for a difficulty tag (light, medium, heavy)."""
    if difficulty == 'light':
        rest = [x for x in ROT if x not in SMALL and x[0] not in PERSONAL]
        return SMALL + rest
    if difficulty == 'heavy':
        return [x for x in ROT if x[0] in STRONG or x == ('pi:stanford-stair-bm', 'claude-opus-5-5') or x[0] in ('sundial', 'native:cursor', 'native:grok')] + [x for x in ROT if x[0] in PERSONAL] + [x for x in ROT if x[0] == 'personal-agy']
    return list(ROT)


def lane_state(plan):
    """(percent used or None, blocked_until epoch or None) for one plan, from the router's own observations and the account's usage read. Read only."""
    now = time.time()
    used, until = None, None
    try: obs = json.load(open(STATE_DIR + '/observations.json'))
    except Exception: obs = {}
    for kind, item in (obs.get(plan, {}).get('limit_events') or {}).items():
        u = item.get('utilization')
        if isinstance(u, (int, float)): used = max(used or 0, u * 100 if u <= 1 else u)
        b = item.get('blocked_until')
        if b:
            t = dt.datetime.fromisoformat(b).timestamp()
            if t > now: until = max(until or 0, t)
    if plan in ('vals-codex', 'stanford-codex', 'personal-codex'):
        home = {'vals-codex': '.codex-vals-skampere1', 'stanford-codex': '.codex-stanford', 'personal-codex': '.codex'}[plan]
        cache = STATE_DIR + '/codex-usage-cache.json'
        try: c = json.load(open(cache))
        except Exception: c = {}
        if not c.get(plan) or now - c[plan]['read_at'] > 300:
            try:
                r = subprocess.run([sys.executable, H + '/.local/bin/codex-usage.py', '--home', H + '/' + home], capture_output=True, text=True, timeout=30)
                c[plan] = dict(json.loads(r.stdout.strip().splitlines()[-1]), read_at=now)
                json.dump(c, open(cache, 'w'))
            except Exception: c[plan] = None
        d = c.get(plan)
        if d:
            used = None
            for w in ('primary', 'secondary'):
                row = d.get(w)
                if row:
                    used = max(used or 0, row['usedPercent'])
                    if row['usedPercent'] >= 80 and row['resetsAt'] > now: until = max(until or 0, row['resetsAt'])
            if d.get('ordinaryUsageAllowed') is False or d.get('rateLimitReachedType'):
                until = max(until or 0, *[d[w]['resetsAt'] for w in ('primary', 'secondary') if d.get(w)] or [now + 3600])
    return used, until


def vals_codex_busy():
    """The Vals Codex profile runs one job at a time (vals-codex.lock); True while another job holds it."""
    try:
        with open(STATE_DIR + '/vals-codex.lock', 'a') as f:
            try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); fcntl.flock(f, fcntl.LOCK_UN); return False
            except BlockingIOError: return True
    except OSError: return False


def lane_returns():
    """Vals and Stanford lanes that are paused or over the 80% reserve and come back: {lane: epoch}."""
    out = {}
    for lane in STRONG:
        used, until = lane_state(lane)
        if lane == 'vals-codex' and not until and vals_codex_busy(): until = time.time() + 240  # one job at a time: busy, back in minutes
        if until: out[lane] = until
    return out


def fmt(t):
    return dt.datetime.fromtimestamp(t).strftime('%a %b %d %H:%M %Z').strip()


def decide_personal(plan, a):
    """None = a personal lane may run now; else (lane, epoch) or (None, None) = queue / stop."""
    if a.urgent or a.force: return None
    if a.difficulty == 'light': return (None, None)
    returns = lane_returns()
    now = time.time()
    soon = {k: v for k, v in returns.items() if v - now <= WAIT_HOURS * 3600}
    if a.difficulty == 'heavy':
        if returns: lane = min(returns, key=returns.get); return (lane, returns[lane])
        return (None, None)
    if soon:
        lane = min(soon, key=soon.get); return (lane, soon[lane])
    if plan in ('personal-codex', 'personal-claude'):
        used, _ = lane_state(plan)
        if used is not None and used >= PERSONAL_SPARE: return 'skip'
    return None


def reread(plan):
    """Re-read a lane whose reading the router found stale: the router's own refresh (a usage read, no prompt) and, for the Claude lanes, the attestation read. True when the refresh ran."""
    ok = False
    try:
        ok = subprocess.run(ROUTER + ['refresh', '--plan', plan], capture_output=True, text=True, timeout=90).returncode == 0
        if plan in CLAUDE_LANES: subprocess.run([sys.executable, H + '/.local/bin/plan-attest-auto', '--plan', plan], stdout=sys.stderr, stderr=sys.stderr, timeout=150)
    except Exception as e: print('plan-rr: re-read failed:', plan, type(e).__name__, file=sys.stderr)
    return ok


def queue_job(a, lane, t):
    os.makedirs(QUEUE, exist_ok=True)
    key = hashlib.sha256((os.path.abspath(a.prompt_file) + os.path.abspath(a.workspace)).encode()).hexdigest()[:10]
    rec = {'id': key, 'prompt_file': os.path.abspath(a.prompt_file), 'workspace': os.path.abspath(a.workspace), 'difficulty': a.difficulty, 'skip': a.skip,
           'vals_only': a.vals_only, 'no_keys': a.no_keys,
           'experiment': a.experiment, 'writing': a.writing, 'allow_paid': a.allow_paid, 'not_before': t, 'not_before_local': fmt(t) if t else None, 'lane': lane,
           'queued_at': dt.datetime.now().isoformat(timespec='seconds')}
    json.dump(rec, open(QUEUE + '/' + key + '.json', 'w'))
    return key


ap = argparse.ArgumentParser(); ap.add_argument('--prompt-file'); ap.add_argument('--workspace')
ap.add_argument('--skip', default='')
ap.add_argument('--experiment', action='store_true')
ap.add_argument('--order', action='store_true')
ap.add_argument('--writing', action='store_true')  # scientific-writing job: the Sundial slot is live
ap.add_argument('--difficulty', choices=['light', 'medium', 'heavy'], default='medium')
ap.add_argument('--urgent', action='store_true')
ap.add_argument('--key-project', action='store_true')  # vb, vb-priv, corr vs ce, anarres: never wait, same as --urgent
ap.add_argument('--wait', action='store_true')  # sleep until the WAIT time and run the job here instead of exiting 5
ap.add_argument('--allow-paid', action='store_true')  # let the run fail over to pay-per-call Pi keys (default off)
ap.add_argument('--vals-only', action='store_true')  # vb-priv stays on Vals lanes (Brando, Dec 7)
ap.add_argument('--no-keys', action='store_true')  # skip every pay-per-call key lane
ap.add_argument('--spend', action='store_true')  # print the pay-per-call key use per lane and exit
ap.add_argument('--queue', action='store_true'); ap.add_argument('--resume'); ap.add_argument('--force', action='store_true')
a = ap.parse_args()
if a.key_project: a.urgent = True
if a.spend:
    tot = {}
    for l in (open(PI_LOG) if os.path.exists(PI_LOG) else []):
        r = json.loads(l); d = tot.setdefault((r['day'], r['plan']), [0, 0, 0]); d[0] += 1; d[1] += r.get('prompt_chars', 0); d[2] += r.get('out_chars', 0)
    for (day, plan), (n, pc, oc) in sorted(tot.items()): print(day, plan, 'jobs', n, 'prompt_chars', pc, 'out_chars', oc)
    sys.exit(0)
if a.queue:
    for f in sorted(os.listdir(QUEUE)) if os.path.isdir(QUEUE) else []:
        r = json.load(open(QUEUE + '/' + f)); print(r['id'], 'not before', r.get('not_before_local'), 'lane', r.get('lane'), r['difficulty'], r['prompt_file'])
    sys.exit(0)
if a.resume:
    r = json.load(open(QUEUE + '/' + a.resume + '.json'))
    a.prompt_file, a.workspace, a.difficulty, a.skip, a.experiment, a.writing = r['prompt_file'], r['workspace'], r['difficulty'], r['skip'], r['experiment'], r['writing']
    a.vals_only = a.vals_only or r.get('vals_only', False)
    a.no_keys = a.no_keys or r.get('no_keys', False)
    a.allow_paid = a.allow_paid or r.get('allow_paid', False)
    if r.get('not_before') and r['not_before'] > time.time() and not a.force and not a.urgent:
        print('plan-rr: WAIT until', r['not_before_local'], 'for', r.get('lane'), '(still queued: ' + a.resume + ')', file=sys.stderr); sys.exit(5)
if not a.order and not (a.prompt_file and a.workspace): ap.error('--prompt-file and --workspace are required')
skip = set(filter(None, a.skip.split(',')))
candidates = order_for(a.difficulty, a.writing)
if os.access(COPILOT, os.X_OK):
    if not os.path.isfile(ROUTER[1]):
        candidates = []  # Standalone Mac without the other router clients.
    private = any(part.startswith('vb-priv') for path in (a.workspace, a.prompt_file)
                  if path for part in os.path.realpath(path).split(os.sep))
    if not (a.vals_only or a.experiment or a.writing or a.difficulty == 'heavy' or private):
        candidates.append(('github-copilot', 'auto'))
LIST = arrange(candidates, a.vals_only, a.no_keys)
if a.order:
    print('difficulty', a.difficulty, '(wait rule: personal lanes only when no Vals/Stanford lane returns within %dh, or --urgent)' % WAIT_HOURS)
    print('rotation: tier 0 least recently served first, then personal, then keys')
    print('\n'.join(p + ' ' + (m or '') + (' (skipped)' if p in skip else '') + (' (pay-per-call: needs --allow-paid)' if is_paid(p) and not a.allow_paid else '') for p, m in LIST)); sys.exit(0)
def agy_ready():
    r = subprocess.run(ROUTER + ['refresh', '--plan', 'personal-agy'], capture_output=True, text=True)
    if r.returncode: return False
    exp = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10)).strftime('%Y-%m-%dT%H:%M:%SZ')
    subprocess.run(ROUTER + ['observe', '--plan', 'personal-agy', '--window', 'auth', '--status', 'ready', '--expires-at', exp,
                             '--source', 'native agy /usage answered'], capture_output=True, text=True)
    return True
for _ap in ('stanford-claude', 'vals-claude-opus'):
    if _ap in skip or not any(plan == _ap for plan, _ in LIST): continue
    # AT-3467/AT-3415: the Claude lanes' attestations lapse every 24 h; renew each from a fresh native read (overage rejected, under 80% used) when under 6 h are left.
    try: subprocess.run([sys.executable, H + '/.local/bin/plan-attest-auto', '--plan', _ap], stdout=sys.stderr, stderr=sys.stderr, timeout=150)
    except Exception as e: print('plan-rr: attest-auto skipped:', _ap, type(e).__name__, file=sys.stderr)
checked = False
personal_cleared = False
for plan, model in LIST:
    if plan in skip: continue
    a_plan = plan  # the rotation's name for the lane (plan is remapped for Cursor and Grok below)
    if is_paid(plan) and not a.allow_paid:
        print('plan-rr: skipped', plan, model or '', 'pay-per-call key (needs --allow-paid)', file=sys.stderr); continue
    if plan == 'sundial':
        if not a.writing: continue
        print('plan-rr: sundial slot reached: do this scientific-writing pass with the Sundial skill (curl -fsSL https://www.sundial.md/start); no model lane ran', file=sys.stderr); sys.exit(4)
    if plan in PERSONAL:
        verdict = decide_personal(plan, a)
        if verdict == 'skip':
            print('plan-rr: skipped', plan, 'over the %d%% spare line for a medium job (use --urgent)' % PERSONAL_SPARE, file=sys.stderr); continue
        if verdict is not None:
            lane, t = verdict
            if lane:
                key = queue_job(a, lane, t)
                print('plan-rr: WAIT until', fmt(t), 'for', lane, '(queued ' + key + '; run: plan-rr --resume ' + key + '). Personal lanes are kept for urgent jobs or when no Vals/Stanford lane returns within %dh.' % WAIT_HOURS, file=sys.stderr)
                if not a.wait: sys.exit(5)
                time.sleep(max(0, t - time.time()))
                os.execv(sys.executable, [sys.executable, os.path.abspath(__file__), '--resume', key, '--force'])
        if verdict is not None and verdict != 'skip' and not verdict[0]:
            print('plan-rr: skipped', plan, 'no Vals or Stanford lane is back soon and this job is', a.difficulty + '; a personal lane is not used without --urgent', file=sys.stderr); continue
    if plan == 'vals-codex' and a.difficulty != 'light':
        for _ in range(24):  # the Vals Codex profile takes one job at a time: wait up to 2 minutes for it before using a lower lane
            if not vals_codex_busy(): break
            time.sleep(5)
    if plan == 'github-copilot':
        try:
            r = subprocess.run([COPILOT, '--prompt-file', os.path.abspath(a.prompt_file)],
                               cwd=a.workspace, capture_output=True, text=True, timeout=215)
        except (OSError, subprocess.TimeoutExpired) as exc:
            record_failure(plan, model, type(exc).__name__)
            continue
        if r.returncode or not r.stdout.strip():
            record_failure(plan, model, 'unavailable or empty answer')
            continue
        note_served(plan, model, a)
        print('plan-rr: ran', plan, model, file=sys.stderr)
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        sys.exit(0)
    if plan.startswith('native:'):
        # Same quota refresh, entitlement and read-only clamp as direct router jobs.
        plan = {'native:cursor': 'personal-cursor', 'native:grok': 'personal-grok'}[plan]
    if plan == 'pi:stanford-stair-bm':
        try: r = subprocess.run([H + '/.local/bin/stair-bm-run', '--prompt-file', a.prompt_file, '--model', model], capture_output=True, text=True, cwd=a.workspace, timeout=STAIR_TIMEOUT)
        except subprocess.TimeoutExpired: r = subprocess.CompletedProcess([], 1, '', 'timeout after %ds' % STAIR_TIMEOUT)
        except OSError as e: r = subprocess.CompletedProcess([], 1, '', type(e).__name__)
        if r.returncode or not r.stdout.strip():
            record_failure(plan, model, 'exit %s %s' % (r.returncode, r.stderr.strip()[-200:])); continue
        note_served(plan, model, a)
        print('plan-rr: ran', plan, model, file=sys.stderr)
        sys.stdout.write(r.stdout); sys.stderr.write(r.stderr); sys.exit(0)
    if plan.startswith('pi:'):
        LOG = H + '/.local/state/plan-router/pi-spend-log.jsonl'
        today = dt.date.today().isoformat()
        used = sum(1 for l in (open(LOG) if os.path.exists(LOG) else []) if json.loads(l)['day'] == today and json.loads(l)['plan'] == plan)
        if used >= KEY_DAILY_CAP or len(open(a.prompt_file).read()) > 20000:  # paid keys: small jobs, 6 a day each until Brando sets a cap
            print('plan-rr: skipped', plan, 'pay-per-call cap (%d jobs a day, 20k characters)' % KEY_DAILY_CAP, file=sys.stderr); continue
        env = dict(os.environ, PATH=PI_PATH + ':' + os.environ.get('PATH', ''))
        # 2026-11-21 (AT-3285): Allen's key runs Argon at high effort; on a 503 or no answer, 3.1 Pro high. Carbon is not used (times out).
        tries = [(model, ['--thinking', 'high']), ('gemini-3.1-pro-preview', ['--thinking', 'high'])] if plan == 'pi:allen-google-veribench' else [(model, [])]
        for model, extra in tries:
            try: r = subprocess.run(['pi', '--provider', plan[3:], '--model', model] + extra + ['-p', open(a.prompt_file).read()], capture_output=True, text=True, cwd=a.workspace, env=env, timeout=240)
            except subprocess.TimeoutExpired: r = subprocess.CompletedProcess([], 1, '', 'timeout')
            except OSError as e: r = subprocess.CompletedProcess([], 1, '', type(e).__name__)
            if not r.returncode and r.stdout.strip(): break
        if r.returncode or not r.stdout.strip():
            record_failure(plan, model, r.stderr.strip()[:200] or 'no answer'); continue
        open(LOG, 'a').write(json.dumps({'day': today, 'at': dt.datetime.now().isoformat(timespec='seconds'), 'plan': plan, 'model': model, 'prompt_chars': len(open(a.prompt_file).read()), 'out_chars': len(r.stdout)}) + '\n')
        note_served(plan, model, a)
        print('plan-rr: ran', plan, model, file=sys.stderr); sys.stdout.write(r.stdout); sys.exit(0)
    if plan == 'personal-agy':
        AGY_LOG = STATE_DIR + '/agy-log.jsonl'
        today = dt.date.today().isoformat()
        used = sum(1 for l in (open(AGY_LOG) if os.path.exists(AGY_LOG) else []) if json.loads(l)['day'] == today)
        if used >= AGY_DAILY_CAP:
            print('plan-rr: skipped personal-agy', 'daily cap of %d jobs reached' % AGY_DAILY_CAP, file=sys.stderr); skip.add(plan); continue
        if not checked: checked = agy_ready()
        if not checked: skip.add(plan); continue
    cmd = ROUTER + ['run', '--plan', plan, '--prompt-file', a.prompt_file, '--workspace', a.workspace]
    if model: cmd += ['--model', model]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout + r.stderr
    if '"skipped"' in out and any(w in out for w in STALE_WORDS):
        # A stale, unknown or missing reading is not an empty lane: re-read it (no prompt probe) and try the lane once more.
        print('plan-rr: re-reading', plan, 'after a stale reading:', out.strip()[:120], file=sys.stderr)
        if reread(plan):
            r = subprocess.run(cmd, capture_output=True, text=True)
            out = r.stdout + r.stderr
    if '"skipped"' in out or 'no eligible plan' in out:
        print('plan-rr: skipped', plan, model or '', out.strip()[:200], file=sys.stderr); continue
    if r.returncode:
        record_failure(plan, model, out.strip()[-200:] or 'exit %s' % r.returncode); continue
    if plan == 'personal-agy': open(STATE_DIR + '/agy-log.jsonl', 'a').write(json.dumps({'day': dt.date.today().isoformat(), 'model': model}) + '\n')
    if not r.returncode: note_served(a_plan, model, a)
    print('plan-rr: ran', plan, model or '(plan default)', 'difficulty', a.difficulty, file=sys.stderr)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr); sys.exit(r.returncode)
print('plan-rr: no route ran' + (' (failed: ' + ', '.join(p + (' ' + m if m else '') for p, m in FAILED) + ')' if FAILED else ''), file=sys.stderr); sys.exit(3)
