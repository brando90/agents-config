#!/usr/bin/env python3
"""Check the portable instruction layer; no model calls or third-party packages."""
from pathlib import Path
import argparse
import os
import re
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
# Local maintenance budgets, not claims about model context windows.
BUDGETS = {
    'AGENTS.md': (6300, 760, 140),
    'CLAUDE.md': (6300, 760, 140),
    'INDEX_RULES.md': (22000, 2750, 240),
}
EXPECTED = {'hard': set(range(1, 12)), 'trigger': set(range(6, 99)),
            'guideline': set(range(14, 26))}
LINK = re.compile(r'\]\((?:<([^>]+)>|([^\s)]+))(?:\s+"[^"]*")?\)')


SKILL_GUIDES = {
    'daily-research-slides': 'workflows/daily-research-slides.md',
    'interactive-html-explainer': 'writing/explanations/interactive-html-explainer.md',
    'llm-judge-recipe': 'workflows/llm-judge-recipe.md',
    'ml-research-practice': 'workflows/ml-research-practice.md',
    'ml-training-recipe': 'workflows/ml-training-recipe.md',
    'ml-research-writing': 'writing/ml_research/ml_research_writing.md',
    'question-screenshot-ingest': 'workflows/question-screenshot-ingest.md',
    'sail-blog-writing': 'writing/ml_research/write-sail-blog-post.md',
    'technical-explainer-style': 'writing/explanations/technical-explainer-style.md',
    'write-abstract': 'writing/ml_research/write-abstract.md',
    'write-blog-post': 'writing/blog/write-blog-post.md',
    'write-derivation-pdf': 'writing/ml_research/write-derivation-pdf.md',
    'write-intro': 'writing/ml_research/write-intro.md',
    'write-linkedin-post': 'writing/ml_research/write-linkedin-post.md',
    'write-poster': 'writing/ml_research/write-poster.md',
    'write-tweet-thread': 'writing/ml_research/write-tweet-thread.md',
}


def guide_copy(source, guide):
    """Keep the same skill text at its original URL, adjusting only local links."""
    def relocate(match):
        target = match[1]
        parts = urlsplit(target)
        if parts.scheme or not parts.path or target.startswith(('/', '~')):
            return match[0]
        dest = os.path.normpath(source.parent / parts.path)
        path = os.path.relpath(dest, guide.parent)
        return '](' + parts._replace(path=path).geturl() + ')'
    return re.sub(r'\]\(([^\s)]+)\)', relocate, source.read_text())


def check_skill_guides(root):
    errors = []
    for name, relative in SKILL_GUIDES.items():
        source = root / 'skills' / name / 'SKILL.md'
        guide = root / relative
        if not source.exists() and not guide.exists():
            continue  # A small instruction test fixture may omit the pair.
        if not source.is_file() or not guide.is_file():
            errors.append(f'Missing skill or original guide: {name} / {relative}')
        elif guide.read_text() != guide_copy(source, guide):
            errors.append(f'{relative} differs from skills/{name}/SKILL.md')
    return errors


def prose(text):
    """Ignore fenced examples when checking Markdown links and heading IDs."""
    result, fence = [], None
    for line in text.splitlines():
        match = re.match(r'^\s*(`{3,}|~{3,})', line)
        if match:
            token = match[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is None:
            result.append(line)
    return '\n'.join(result)


def anchors(text):
    result, used = set(), {}
    for title in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', prose(text), re.M):
        title = re.sub(r'<[^>]+>', '', title).lower()
        title = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', title)
        slug = ''.join(c for c in title if c in '-_ ' or unicodedata.category(c)[0] in 'LN').replace(' ', '-')
        suffix = used.get(slug, 0)
        used[slug] = suffix + 1
        result.add(slug + (f'-{suffix}' if suffix else ''))
    result.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', text))
    return result


def check(root=ROOT):
    errors, counts = check_skill_guides(root), {}
    for name, (byte_cap, word_cap, line_cap) in BUDGETS.items():
        path = root / name
        if not path.is_file():
            errors.append(f'Missing startup file: {name}')
            continue
        raw = path.read_bytes()
        text = raw.decode('utf-8')
        counts[name] = (len(raw), len(text.split()), len(text.splitlines()))
        for label, value, cap in zip(('bytes', 'words', 'lines'), counts[name], (byte_cap, word_cap, line_cap)):
            if value > cap:
                errors.append(f'{name}: {value} {label} exceeds local budget {cap}')
    entries = [root / name for name in ('AGENTS.md', 'CLAUDE.md')]
    if all(p.is_file() for p in entries):
        bodies = [re.sub(r'(?m)^\*\*Doc link:\*\*.*$', '', p.read_text()) for p in entries]
        if bodies[0] != bodies[1]:
            errors.append('AGENTS.md and CLAUDE.md shared content differs')
    index_path = root / 'INDEX_RULES.md'
    if not index_path.is_file():
        return errors, counts, 0, 0
    index = prose(index_path.read_text())
    for label, kind, number in re.findall(r'\[(\d+)\]\(rules/[^)]+#(trigger|guideline)-rule-(\d+)\)', index):
        if label != number:
            errors.append(f'Index label {label} points to {kind} rule {number}')
    for label, number in re.findall(r'^(\d+)\. .*?\[Details\]\(rules/[^)]+#hard-rule-(\d+)\)', index, re.M):
        if label != number:
            errors.append(f'Hard Rule label {label} points to rule {number}')
    seen = {kind: set() for kind in EXPECTED}
    rule_files = sorted((root / 'rules').glob('*.md'))
    for path in rule_files:
        contents = prose(path.read_text())
        for heading in re.finditer(r'^## (Hard|Trigger|Guideline) Rule (\d+)$', contents, re.M):
            kind, number = heading[1].lower(), int(heading[2])
            body = contents[heading.end():].split('\n## ', 1)[0].strip()
            if not body:
                errors.append(f'{path.name}: empty {kind} rule {number}')
            if number in seen[kind]:
                errors.append(f'Duplicate {kind} rule {number}')
            seen[kind].add(number)
            dest = f'{path.relative_to(root).as_posix()}#{kind}-rule-{number}'
            if f']({dest})' not in index:
                errors.append(f'Index does not route to {dest}')
    for kind, expected in EXPECTED.items():
        if seen[kind] != expected:
            errors.append(f'{kind} coverage mismatch: missing={sorted(expected-seen[kind])}, extra={sorted(seen[kind]-expected)}')
    paths = entries + [root / 'INDEX_RULES.md', root / 'CATALOG.md'] + rule_files
    # Include task instructions even when no startup document links to them.
    for name in ('README.md', 'docs/setup-reference.md', 'docs/reference/background.md',
                 'tools/plan-router/README.md', 'jobs-inbox/README.md'):
        if (root / name).is_file():
            paths.append(root / name)
    for folder in ('docs/instruction-audit', 'skills', 'writing', 'workflows',
                   'machine', 'config', 'plugins', 'personal', 'automation'):
        for directory, subdirs, filenames in os.walk(root / folder):
            # Installed packages, local profiles and archived design notes are out of scope.
            excluded = {'node_modules', '.venv', 'private', 'private-skills', 'agent-board-design'}
            subdirs[:] = sorted(name for name in subdirs if name not in excluded)
            paths.extend(Path(directory) / name for name in sorted(filenames) if name.endswith('.md'))
    link_count = 0
    for path in paths:
        if not path.is_file():
            errors.append(f'Missing routed document: {path.relative_to(root)}')
            continue
        for match in LINK.finditer(prose(path.read_text())):
            target = match[1] or match[2]
            parts = urlsplit(target)
            if parts.scheme or target.startswith(('/', '~')):
                continue
            dest = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if not dest.exists():
                errors.append(f'{path.relative_to(root)}: missing link {target}')
            elif parts.fragment and dest.suffix == '.md' and unquote(parts.fragment) not in anchors(dest.read_text()):
                errors.append(f'{path.relative_to(root)}: missing anchor {target}')
            link_count += 1
    return errors, counts, sum(map(len, seen.values())), link_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='Check an isolated fixture or checkout')
    args = parser.parse_args()
    errors, counts, rules, links = check(args.root.resolve())
    for name, (size, words, lines) in counts.items():
        print(f'{name}: {size} bytes, {words} words, {lines} lines')
    print(f'Rules routed: {rules}; local links checked: {links}')
    for error in errors:
        print(f'ERROR: {error}')
    print(f'{"FAIL" if errors else "PASS"}: {len(errors)} errors')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
