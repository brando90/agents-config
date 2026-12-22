#!/usr/bin/env python3
"""Use one verified GitHub Copilot allowance for unpinned prompt-only jobs."""
import argparse
import fcntl
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from time import time

ROOT = Path.home() / '.local/state/plan-router/copilot'
STATE = ROOT / 'account.json'
CAP = 30  # Minimum accepted by Copilot CLI 1.0.129.
RESERVE = 20
ID = 'github-copilot'
BASE = ['--no-auto-update', '--disable-builtin-mcps', '--no-custom-instructions',
        '--sync-session=off', '--no-color', '--log-level', 'none']


def environment():
    # The GitHub CLI may use a classic token that takes precedence over Copilot OAuth.
    return {k: os.environ[k] for k in ('PATH', 'HOME', 'USER', 'LOGNAME', 'LANG',
            'TMPDIR', 'SHELL', 'TERM', 'XDG_CONFIG_HOME') if k in os.environ}


def parse_meter(screen, login):
    clean = re.sub(r'\s+', ' ', re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', screen))
    if not re.search(r'Active account \(credentials & quota\)\s*' + re.escape(login)
                     + r'\s*\(GitHub\)', clean, re.I):
        raise ValueError('Copilot account not verified')
    area = clean.rsplit('Active account/provider usage', 1)[-1]
    if 'Active account/provider usage' not in clean or 'additional usage' in area.lower():
        raise ValueError('no included usage reading')
    limits = [float(n) for n in re.findall(r'(\d+(?:\.\d+)?)% used', area)]
    budget = re.search(r'/\s*([\d,]+)\s*AIC\b', area)
    if not limits or not budget or 'Plan' not in area or max(limits) > 100:
        raise ValueError('missing Copilot meter')
    left = 100 - max(limits)
    return {'left': left, 'reported_left': left, 'total': int(budget[1].replace(',', '')), 'read': time()}


def meter(login):
    import pexpect
    # One-time trust only for an empty, disposable directory. No prompt probe.
    with tempfile.TemporaryDirectory() as folder:
        child = pexpect.spawn('copilot', BASE, cwd=folder, dimensions=(65, 180),
                              env=dict(environment(), TERM='xterm-256color'),
                              timeout=10, encoding='utf8', codec_errors='replace')
        try:
            child.expect_exact('Do you trust the files in this folder?')
            child.expect(r'1\.\s*(?:\x1b\[[0-9;]*m)*Yes')
            child.send('\r')
            child.expect_exact('Manual Approval')
            child.send('/usage')
            child.send('\r')
            child.expect_exact('Active account/provider usage')
            screen = child.before + child.after
            child.expect_exact('AIC')
            screen += child.before + child.after
            try:
                screen += child.read_nonblocking(65536, timeout=0.5)
            except pexpect.TIMEOUT:
                pass
            return parse_meter(screen, login)
        except (pexpect.TIMEOUT, pexpect.EOF, pexpect.ExceptionPexpect):
            raise ValueError('Copilot /usage unavailable') from None
        finally:
            child.close(force=True)


def usable(m):
    # Leave another percentage point for whole-percent rounding at the provider.
    return 0 < m['total'] and 0 <= m['left'] <= 100 and (m['left'] - RESERVE - 1) * m['total'] >= 100 * CAP


def save(a):
    tmp = STATE.with_suffix('.new')
    tmp.write_text(json.dumps(a, sort_keys=True) + '\n')
    tmp.replace(STATE)


def row(a):
    if a['plan'] not in ('free', 'student') or not 0 <= time() - a['verified'] < 30 * 86400:
        raise ValueError('verify plan and billing again')
    m = a['meter']
    if not usable(m):
        raise ValueError('Copilot allowance below reserve plus job cap')
    return dict(id=ID, group='other', cli='copilot-rr', label='GitHub Copilot ' + a['plan'].title(),
                jobs=['general', 'light', 'medium', 'coding'], reserve_pct=RESERVE,
                how='copilot-rr --prompt-file PATH. Unpinned prompts only. Exclude experiments and Vals-only work.',
                read=datetime.fromtimestamp(m['read'], timezone.utc).isoformat(),
                windows={'included': {'left_pct': m['left']}})


def run(prompt, state):
    m = state['meter']
    if not usable(m):
        raise ValueError('insufficient included credits')
    with tempfile.TemporaryDirectory() as folder:
        usage = Path(folder) / 'usage.json'
        # No repository access, hidden project instructions, tool approvals or prompt in argv.
        cmd = ['copilot', *BASE, '--model', 'auto', '--max-ai-credits', str(CAP),
               '--usage-output-file', str(usage), '--available-tools', '--deny-tool',
               'shell', 'write', 'read', '--no-ask-user', '--silent']
        result = subprocess.run(cmd, env=environment(), cwd=folder, input=prompt,
                                capture_output=True, text=True, timeout=180)
        if result.returncode or not result.stdout.strip():
            raise ValueError('Copilot returned no usable answer')
        metrics = json.loads(usage.read_text())
        cost = metrics['totalNanoAiu'] / 1e9
        models = list(metrics['modelMetrics'])
        if not models or not 0 < cost <= CAP:
            raise ValueError('missing or out-of-budget model receipt')
        receipt = dict(time=time(), plan=state['plan'], models=models, credits=cost)
        with (ROOT / 'usage.jsonl').open('a') as handle:
            print(json.dumps(receipt), file=handle)
        print(json.dumps(receipt), file=sys.stderr)
        return result.stdout, cost


def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', choices=['free', 'student'], help='verify only after checking the current plan and paid usage on GitHub')
    mode.add_argument('--snapshot-row', action='store_true')
    mode.add_argument('--prompt-file', type=Path)
    mode.add_argument('--status', action='store_true')
    p.add_argument('--account')
    p.add_argument('--included-only', action='store_true')
    args = p.parse_args()
    os.umask(0o077)
    ROOT.mkdir(parents=True, exist_ok=True)
    with (ROOT / 'lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if not shutil.which('copilot'):
            raise ValueError('missing copilot executable')
        if args.verify:
            if not args.account or not args.included_only:
                p.error('--verify requires --account and --included-only')
            a = {'plan': args.verify, 'login': args.account, 'verified': time()}
        else:
            a = json.loads(STATE.read_text())
            if not 0 <= time() - a['verified'] < 30 * 86400 or a['plan'] not in ('free', 'student'):
                raise ValueError('verify plan and billing again')
        if args.snapshot_row and 0 <= time() - a['meter']['read'] <= 300:
            print(json.dumps(row(a)))
            return
        m = meter(a['login'])
        old = a.get('meter')
        if old and old['total'] == m['total'] and 0 <= time() - a.get('charged', 0) < 300:
            m['left'] = min(m['left'], old['left'])
        a['meter'] = m
        if args.status or args.snapshot_row:
            save(a)
            print(json.dumps(row(a) if args.snapshot_row else a))
            return
        prompt = ('Python: def f(a): return [x*x for x in a if x%2]. For f([-3,0,2,5]) '
                  'reply only with the JSON array. No tools.' if args.verify else args.prompt_file.read_text())
        if not prompt.strip():
            raise ValueError('empty prompt')
        answer, cost = run(prompt, a)
        if args.verify and json.loads(answer) != [9, 25]:
            raise ValueError('Copilot verification answer failed')
        m['left'] = math.floor((m['left'] - 100 * cost / m['total']) * 100) / 100
        a['charged'] = time()
        save(a)
        print(answer.strip())


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError, KeyError, ImportError, subprocess.TimeoutExpired) as exc:
        print('copilot-rr unavailable:', str(exc) if type(exc) is ValueError else type(exc).__name__, file=sys.stderr)
        sys.exit(3)
