#!/usr/bin/env python3
"""Check the portable instruction layer; no model calls or third-party packages."""
from pathlib import Path
import argparse
import os
import re
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
# Local maintenance budgets (bytes, words, lines), not claims about model context windows.
# The entry files are budgeted without their `## Skill settings` section, which has its own cap.
BUDGETS = {
    'AGENTS.md': (6400, 770, 140),
    'CLAUDE.md': (6400, 770, 140),
    'INDEX_RULES.md': (22000, 2750, 240),
}
SETTINGS_BUDGET = (7000, 780, 160)
SETTINGS_HEADING = re.compile(r'(?m)^## Skill settings[ \t]*$')
SETTING_BULLET = re.compile(r'^- \*\*([^*]+?):\*\* \S')
SETTINGS_POINTER = re.compile(r'\byour (?:`([a-z0-9-]+)` )?settings\b')
SETTINGS_ROW = re.compile(r'^\| `([a-z0-9-]+)` \| ([^|]+?) \| ([^|]+?) \|$')
UNRESOLVED = re.compile(r'\b(?:UNRESOLVED|TODO|TBD)\b')
EXPECTED = {'hard': set(range(1, 12)), 'trigger': set(range(6, 99)),
            'guideline': set(range(14, 26))}
LINK = re.compile(r'\]\((?:<([^>]+)>|([^\s)]+))(?:\s+"[^"]*")?\)')


# Documents that moved into a skill leave a stub at the old path so inbound links keep working.
STUB_FOLDERS = ('workflows', 'writing')
STUB_KEPT = ('workflows/smart-job-agent-prompt.md', 'workflows/agent-board-design')
STUB_LINE = re.compile(r'^Moved to the `([a-z0-9-]+)` skill: \[[^\]]+\]\(((?:\.\./)+skills/([a-z0-9-]+)/([^)#\s]+))\)\.$', re.M)
STUB_MAX_BYTES = 1200


def check_stubs(root):
    """Every Markdown file in the stub folders, except the kept ones, is a short pointer to a skill file."""
    errors, stubs = [], set()
    for folder in STUB_FOLDERS:
        if not (root / folder).is_dir():
            continue
        for path in sorted((root / folder).rglob('*.md')):
            relative = path.relative_to(root).as_posix()
            if any(relative == kept or relative.startswith(kept + '/') for kept in STUB_KEPT):
                continue
            text = path.read_text()
            matches = STUB_LINE.findall(text)
            if len(matches) != 1:
                errors.append(f'{relative}: neither a kept file nor a stub (one "Moved to the `skill` skill" line)')
                continue
            skill, link, skill_folder, inside = matches[0]
            stubs.add(path.resolve())
            if len(text.encode()) > STUB_MAX_BYTES:
                errors.append(f'{relative}: stub is longer than {STUB_MAX_BYTES} bytes')
            if skill != skill_folder:
                errors.append(f'{relative}: stub names skill {skill} but links skill {skill_folder}')
            target = (path.parent / link).resolve()
            skill_file = root / 'skills' / skill_folder / 'SKILL.md'
            if not target.is_file():
                continue  # the link check reports the missing target
            if not skill_file.is_file():
                errors.append(f'{relative}: stub names missing skill {skill_folder}')
            elif inside != 'SKILL.md' and inside not in skill_file.read_text():
                errors.append(f'skills/{skill_folder}/SKILL.md does not name {inside}, which {relative} points to')
    return errors, stubs


RULE_HEADING = re.compile(r'^## (Hard|Trigger|Guideline) Rule (\d+)$', re.M)
# A rules/ stub points at the skill reference that holds the full rule text.
STUB_POINTER = re.compile(r'\]\(\.\./skills/([a-z0-9-]+)/references/([^)#\s]+\.md)#(hard|trigger|guideline)-rule-(\d+)\)')
# A skill's `Rule aliases` line links the same reference heading from the skill.
SKILL_ALIAS = re.compile(r'\]\(references/([^)#\s]+\.md)#(hard|trigger|guideline)-rule-(\d+)\)')
INDEX_SECTIONS = {'Hard Rules': 'hard', 'Trigger Rules': 'trigger', 'Guidelines': 'guideline'}
# Each index line names the skill that holds the rule, by name: Skill: `x`. / | `x`: / - N `x`:
INDEX_ROUTE = {
    'hard': re.compile(r'^(\d+)\. \*\*.* Skill: `([a-z0-9-]+)`\.$'),
    'trigger': re.compile(r'^\| (\d+) \| .*? \| `([a-z0-9-]+)`: '),
    'guideline': re.compile(r'^- (\d+) `([a-z0-9-]+)`: '),
}
# Folders whose Markdown is checked for broken links and for links into the rules/ aliases.
LINK_FOLDERS = ('docs/instruction-audit', 'skills', 'writing', 'workflows',
                'machine', 'config', 'plugins', 'personal', 'automation')
LIVE_FOLDERS = ('skills', 'writing', 'workflows', 'machine', 'plugins', 'personal', 'automation')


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


def frontmatter(text):
    match = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not match:
        return None
    fields = {}
    for line in match[1].splitlines():
        key, sep, value = line.partition(':')
        if sep and key.strip() and not line.startswith((' ', '\t')):
            fields[key.strip()] = value.strip()
    return fields


def skill_dirs(root):
    base = root / 'skills'
    if not base.is_dir():
        return []
    return sorted(p for p in base.iterdir() if p.is_dir() and (p / 'SKILL.md').is_file())


def check_skills(root):
    """Every skill: name equals folder and description says when to use it."""
    errors = []
    for folder in skill_dirs(root):
        fields = frontmatter((folder / 'SKILL.md').read_text())
        where = f'skills/{folder.name}/SKILL.md'
        if fields is None:
            errors.append(f'{where}: missing frontmatter')
            continue
        if fields.get('name') != folder.name:
            errors.append(f'{where}: name {fields.get("name")!r} does not match folder')
        description = fields.get('description', '')
        if 'Use when' not in description:
            errors.append(f'{where}: description lacks "Use when"')
        elif len(description) > 1024:
            errors.append(f'{where}: description is {len(description)} characters (limit 1024)')
    return errors


def check_skill_listing(root):
    """skills/README.md lists every skill folder, and every listed skill exists."""
    readme = root / 'skills/README.md'
    if not readme.is_file():
        return []
    listed = set(re.findall(r'\]\(([a-z0-9-]+)/SKILL\.md\)', prose(readme.read_text())))
    present = {p.name for p in skill_dirs(root)}
    errors = [f'skills/README.md does not list skill {name}' for name in sorted(present - listed)]
    errors += [f'skills/README.md lists missing skill {name}' for name in sorted(listed - present)]
    return errors


def index_routes(index, root, errors):
    """Map (kind, number) to the skill each index line names."""
    routes, kind = {}, None
    for line in index.splitlines():
        heading = re.match(r'^## (.+?)\s*(?:\(.*\))?$', line)
        if heading:
            kind = next((v for k, v in INDEX_SECTIONS.items() if heading[1].startswith(k)), None)
            continue
        match = INDEX_ROUTE[kind].match(line) if kind else None
        if not match:
            continue
        number, name = int(match[1]), match[2]
        if not (root / 'skills' / name / 'SKILL.md').is_file():
            errors.append(f'Index routes {kind} rule {number} to missing skill {name}')
        if (kind, number) in routes:
            errors.append(f'Index routes {kind} rule {number} more than once')
        routes[(kind, number)] = name
    return routes


def split_settings(text):
    """Split an entry file into its instructions and its `## Skill settings` section."""
    match = SETTINGS_HEADING.search(text)
    if not match:
        return text, ''
    following = re.search(r'(?m)^## ', text[match.end():])
    stop = match.end() + following.start() if following else len(text)
    return (text[:match.start()] + text[stop:]).rstrip('\n') + '\n', text[match.start():stop]


def settings_blocks(section, where, errors):
    """Map each `### skill` block to the names of its `- **Setting:** value` bullets."""
    blocks, current = {}, None
    for line in prose(section).splitlines():
        heading = re.match(r'^### (.+?)\s*$', line)
        if heading:
            current = heading[1]
            if current in blocks:
                errors.append(f'{where}: duplicate settings block {current}')
            blocks.setdefault(current, [])
            continue
        bullet = SETTING_BULLET.match(line)
        if current and bullet:
            blocks[current].append(bullet[1])
    return blocks


def settings_pointers(root):
    """Map each settings block name to the skills whose SKILL.md reads it: `your `x` settings`, or `your settings` for its own."""
    pointers = {}
    for folder in skill_dirs(root):
        text = ' '.join(prose((folder / 'SKILL.md').read_text()).split())
        for match in SETTINGS_POINTER.finditer(text):
            pointers.setdefault(match[1] or folder.name, set()).add(folder.name)
    return pointers


def settings_table(root):
    """The `(skill, setting)` rows of the skills/README.md Settings table, with the section found or not."""
    readme = root / 'skills/README.md'
    text = prose(readme.read_text()) if readme.is_file() else ''
    match = re.search(r'(?m)^## Settings[ \t]*$', text)
    if not match:
        return None
    following = re.search(r'(?m)^## ', text[match.end():])
    section = text[match.end():match.end() + following.start()] if following else text[match.end():]
    rows = [SETTINGS_ROW.match(line) for line in section.splitlines()]
    return [(row[1], row[2].strip()) for row in rows if row and row[1] != 'Skill']


def check_settings(root, section, errors):
    """Settings blocks, the skills that read them and the README table agree."""
    blocks = settings_blocks(section, 'CLAUDE.md', errors)
    pointers = settings_pointers(root)
    present = {p.name for p in skill_dirs(root)}
    for name, settings in blocks.items():
        if name not in present:
            errors.append(f'CLAUDE.md: settings block {name} names no skill')
        if not settings:
            errors.append(f'CLAUDE.md: settings block {name} has no `- **Setting:** value` bullet')
        if name not in pointers:
            errors.append(f'CLAUDE.md: settings block {name} is not read by any skill')
    for name, readers in sorted(pointers.items()):
        if name not in blocks:
            errors.append(f'{", ".join(sorted(readers))} reads your {name} settings, but CLAUDE.md has no `### {name}` block')
    for line in section.splitlines():
        if UNRESOLVED.search(line):
            errors.append(f'CLAUDE.md: unresolved settings text: {line.strip()}')
    table = settings_table(root)
    expected = [(name, setting) for name, settings in blocks.items() for setting in settings]
    if table is None:
        if expected:
            errors.append('skills/README.md has no Settings section')
    else:
        errors += [f'skills/README.md Settings table lacks {name}: {setting}' for name, setting in expected if (name, setting) not in table]
        errors += [f'skills/README.md Settings table lists {name}: {setting}, which CLAUDE.md lacks' for name, setting in table if (name, setting) not in expected]
        errors += [f'skills/README.md Settings table repeats {name}: {setting}' for name, setting in set(t for t in table if table.count(t) > 1)]
    return len(blocks), len(expected)


def check_rules(root, routes, errors):
    """rules/ stubs keep the numbered anchors; the text, its alias and its index route live with the skill."""
    seen = {kind: set() for kind in EXPECTED}
    rule_files = sorted((root / 'rules').glob('*.md'))
    for path in rule_files:
        contents = prose(path.read_text())
        for heading in RULE_HEADING.finditer(contents):
            kind, number = heading[1].lower(), int(heading[2])
            body = contents[heading.end():].split('\n## ', 1)[0].strip()
            if not body:
                errors.append(f'{path.name}: empty {kind} rule {number}')
            if number in seen[kind]:
                errors.append(f'Duplicate {kind} rule {number}')
            seen[kind].add(number)
            pointers = [m for m in STUB_POINTER.finditer(body) if m[3] == kind and int(m[4]) == number]
            if not pointers:
                errors.append(f'{path.name}: {kind} rule {number} does not point to its skill reference')
                continue
            skill, stem = pointers[0][1], pointers[0][2]
            folder = root / 'skills' / skill
            reference = folder / 'references' / stem
            text = prose(reference.read_text()) if reference.is_file() else ''
            target = re.search(rf'^## {kind.title()} Rule {number}$', text, re.M)
            if not target:
                errors.append(f'skills/{skill}/references/{stem}: missing {kind} rule {number}')
            elif not text[target.end():].split('\n## ', 1)[0].strip():
                errors.append(f'{stem}: empty {kind} rule {number}')
            skill_text = prose((folder / 'SKILL.md').read_text()) if (folder / 'SKILL.md').is_file() else ''
            if f']({"references/" + stem}#{kind}-rule-{number})' not in skill_text:
                errors.append(f'skills/{skill}/SKILL.md lacks the alias for {kind} rule {number}')
            if routes.get((kind, number)) != skill:
                errors.append(f'Index does not route {kind} rule {number} to the {skill} skill')
    for kind, expected in EXPECTED.items():
        if seen[kind] != expected:
            errors.append(f'{kind} coverage mismatch: missing={sorted(expected-seen[kind])}, extra={sorted(seen[kind]-expected)}')
    definitions = {}
    for folder in skill_dirs(root):
        for reference in sorted((folder / 'references').glob('*.md')):
            for heading in RULE_HEADING.finditer(prose(reference.read_text())):
                kind, number = heading[1].lower(), int(heading[2])
                definitions.setdefault((kind, number), []).append(f'skills/{folder.name}/references/{reference.name}')
                if number not in seen[kind]:
                    errors.append(f'skills/{folder.name}/references/{reference.name}: {kind} rule {number} has no rules/ alias')
    for (kind, number), places in sorted(definitions.items()):
        if len(places) > 1:
            errors.append(f'{kind.title()} rule {number} is defined {len(places)} times: {", ".join(places)}')
    return rule_files, sum(map(len, seen.values()))


def check_budget(label, measured, caps, errors):
    for unit, value, cap in zip(('bytes', 'words', 'lines'), measured, caps):
        if value > cap:
            errors.append(f'{label}: {value} {unit} exceeds local budget {cap}')


def check(root=ROOT):
    errors, counts, sections = [], {}, {}
    for name, caps in BUDGETS.items():
        path = root / name
        if not path.is_file():
            errors.append(f'Missing startup file: {name}')
            continue
        text = path.read_bytes().decode('utf-8')
        if name != 'INDEX_RULES.md':
            text, sections[name] = split_settings(text)
        counts[name] = (len(text.encode('utf-8')), len(text.split()), len(text.splitlines()))
        check_budget(name, counts[name], caps, errors)
        if sections.get(name):
            label = f'{name} settings'
            counts[label] = (len(sections[name].encode('utf-8')), len(sections[name].split()), len(sections[name].splitlines()))
            check_budget(label, counts[label], SETTINGS_BUDGET, errors)
    entries = [root / name for name in ('AGENTS.md', 'CLAUDE.md')]
    if all(p.is_file() for p in entries):
        bodies = [re.sub(r'(?m)^\*\*Doc link:\*\*.*$', '', p.read_text()) for p in entries]
        if bodies[0] != bodies[1]:
            errors.append('AGENTS.md and CLAUDE.md shared content differs')
    index_path = root / 'INDEX_RULES.md'
    if not index_path.is_file():
        return errors, counts, 0, 0
    stub_errors, stubs = check_stubs(root)
    errors += check_skills(root) + check_skill_listing(root) + stub_errors
    settings = sections.get('CLAUDE.md') or sections.get('AGENTS.md') or ''
    counts['settings blocks'] = check_settings(root, settings, errors) + (0,)
    routes = index_routes(prose(index_path.read_text()), root, errors)
    rule_files, rules = check_rules(root, routes, errors)
    paths = entries + [root / 'INDEX_RULES.md', root / 'CATALOG.md'] + rule_files
    # Include task instructions even when no startup document links to them.
    for name in ('README.md', 'docs/setup-reference.md', 'docs/reference/background.md',
                 'tools/plan-router/README.md', 'jobs-inbox/README.md'):
        if (root / name).is_file():
            paths.append(root / name)
    for folder in LINK_FOLDERS:
        for directory, subdirs, filenames in os.walk(root / folder):
            # Installed packages, local profiles and archived design notes are out of scope.
            excluded = {'node_modules', '.venv', 'private', 'private-skills', 'agent-board-design'}
            subdirs[:] = sorted(name for name in subdirs if name not in excluded)
            paths.extend(Path(directory) / name for name in sorted(filenames) if name.endswith('.md'))
    live = tuple((root / folder).resolve() for folder in LIVE_FOLDERS)
    aliases = (root / 'rules').resolve()
    audit = (root / 'docs/instruction-audit').resolve()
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
            elif aliases in dest.parents and any(base in path.resolve().parents for base in live):
                errors.append(f'{path.relative_to(root)}: links the rules/ alias {target}; link the skill instead')
            elif dest in stubs and path.resolve() not in stubs and audit not in path.resolve().parents:
                errors.append(f'{path.relative_to(root)}: links the stub {target}; link the skill instead')
            link_count += 1
    return errors, counts, rules, link_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='Check an isolated fixture or checkout')
    args = parser.parse_args()
    root = args.root.resolve()
    errors, counts, rules, links = check(root)
    for name, (size, words, lines) in counts.items():
        if name == 'settings blocks':
            print(f'{name}: {size} blocks, {words} settings')
        else:
            print(f'{name}: {size} bytes, {words} words, {lines} lines')
    print(f'Rules routed: {rules}; skills checked: {len(skill_dirs(root))}; local links checked: {links}')
    for error in errors:
        print(f'ERROR: {error}')
    print(f'{"FAIL" if errors else "PASS"}: {len(errors)} errors')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
