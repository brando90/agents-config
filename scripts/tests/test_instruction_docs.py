#!/usr/bin/env python3
"""Regression checks for instruction routing failures that silently drop policy."""
from pathlib import Path
import json
import os
import re
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import _path  # noqa: F401  (puts scripts/ on sys.path)
import check_instruction_docs as checker


class InstructionDocsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'rules').mkdir()
        for name in ('AGENTS.md', 'CLAUDE.md'):
            (self.root / name).write_text(f'# Entry\n**Doc link:** https://example.org/{name}\nRead INDEX_RULES.md.\n')
        # Skill alpha holds every rule except trigger 51, which skill beta holds.
        rules = [(kind, number) for kind, numbers in checker.EXPECTED.items() for number in sorted(numbers)]
        self.skill_of = {rule: 'beta' if rule == ('trigger', 51) else 'alpha' for rule in rules}
        for skill in ('alpha', 'beta'):
            mine = [rule for rule in rules if self.skill_of[rule] == skill]
            folder = self.root / 'skills' / skill
            (folder / 'references').mkdir(parents=True)
            aliases = ', '.join(f'[{kind.title()} Rule {n}](references/contract.md#{kind}-rule-{n})' for kind, n in mine)
            self.write_skill(skill, f'**Rule aliases:** {aliases}.\n')
            (folder / 'references/contract.md').write_text(
                '\n'.join(f'## {kind.title()} Rule {n}\n\nRequired action.\n' for kind, n in mine))
        (self.root / 'rules/contract.md').write_text('\n'.join(
            f'## {kind.title()} Rule {n}\n\nMoved to the `{self.skill_of[(kind, n)]}` skill: '
            f'[contract](../skills/{self.skill_of[(kind, n)]}/references/contract.md#{kind}-rule-{n}).\n'
            for kind, n in rules))
        self.write_index(self.skill_of)
        (self.root / 'CATALOG.md').write_text('# Catalog\n')
        (self.root / 'skills/README.md').write_text(
            '# Skills\n\n| Skill | What it does |\n|---|---|\n'
            '| [`alpha`](alpha/SKILL.md) | A |\n| [`beta`](beta/SKILL.md) | B |\n')

    def write_skill(self, name, body='', description=None):
        folder = self.root / 'skills' / name
        folder.mkdir(parents=True, exist_ok=True)
        description = f'Use when testing {name}.' if description is None else description
        (folder / 'SKILL.md').write_text(
            f'---\nname: {name}\ndescription: {description}\n---\n\n# {name}\n\n{body}')
        return folder

    def write_index(self, skill_of):
        """An index that routes each numbered rule to a skill by name."""
        lines = ['## Hard Rules (every response, never skip)', '']
        lines += [f'{n}. **Rule {n}.** Text. Skill: `{skill_of[("hard", n)]}`.' for n in sorted(checker.EXPECTED['hard'])]
        lines += ['', '## Trigger Rules (mandatory when triggered)', '', '| Rule | When | Skill and action |', '|---|---|---|']
        lines += [f'| {n} | When | `{skill_of[("trigger", n)]}`: Action. |' for n in sorted(checker.EXPECTED['trigger'])]
        lines += ['', '## Guidelines (best practices)', '']
        lines += [f'- {n} `{skill_of[("guideline", n)]}`: Text.' for n in sorted(checker.EXPECTED['guideline'])]
        (self.root / 'INDEX_RULES.md').write_text('\n'.join(lines) + '\n')

    SETTINGS = ('## Skill settings\n\nEach skill reads its own block.\n\n'
                '### alpha\n\n- **Mail:** a@example.org.\n- **Folder:** ~/x.\n\n'
                '### beta\n\n- **Mode:** fast.\n')

    def write_entries(self, core, section):
        for name in ('AGENTS.md', 'CLAUDE.md'):
            (self.root / name).write_text(core + '\n' + section)

    def add_settings(self):
        """Give the fixture a settings section, the skills that read it and the README table."""
        for name in ('AGENTS.md', 'CLAUDE.md'):
            path = self.root / name
            path.write_text(path.read_text() + '\n' + self.SETTINGS)
        for skill in ('alpha', 'beta'):
            path = self.root / 'skills' / skill / 'SKILL.md'
            path.write_text(path.read_text() + '\nRead your settings.\n')
        readme = self.root / 'skills/README.md'
        readme.write_text(readme.read_text() + '\n## Settings\n\n| Skill | Setting | Default |\n|---|---|---|\n'
                          '| `alpha` | Mail | None |\n| `alpha` | Folder | None |\n| `beta` | Mode | None |\n')

    def replace_in(self, relative, old, new, count=-1):
        path = self.root / relative
        text = path.read_text()
        self.assertIn(old, text, relative)
        path.write_text(text.replace(old, new, count))

    def errors(self):
        return checker.check(self.root)[0]

    def test_complete_portable_contract(self):
        self.assertEqual(self.errors(), [])

    def test_long_single_line_is_not_hidden_by_line_count(self):
        for name in ('AGENTS.md', 'CLAUDE.md'):
            (self.root / name).write_text('x' * (checker.BUDGETS[name][0] + 1))
        self.assertTrue(any('bytes exceeds' in e for e in self.errors()))

    def test_entrypoint_byte_budget_boundary_is_allowed(self):
        for name in ('AGENTS.md', 'CLAUDE.md'):
            (self.root / name).write_text('x' * checker.BUDGETS[name][0])
        self.assertEqual(self.errors(), [])

    def test_entrypoint_drift_is_detected(self):
        (self.root / 'CLAUDE.md').write_text('Contradictory instructions.\n')
        self.assertIn('AGENTS.md and CLAUDE.md shared content differs', self.errors())

    def test_missing_and_duplicate_rules_are_detected(self):
        p = self.root / 'rules/contract.md'
        p.write_text(p.read_text().replace('## Trigger Rule 61', '## Trigger Rule 60'))
        errors = self.errors()
        self.assertIn('Duplicate trigger rule 60', errors)
        self.assertTrue(any('missing=[61]' in e for e in errors))

    def test_unrouted_rule_is_detected(self):
        p = self.root / 'INDEX_RULES.md'
        p.write_text('\n'.join(line for line in p.read_text().splitlines() if not line.startswith('| 43 |')))
        self.assertIn('Index does not route trigger rule 43 to the alpha skill', self.errors())

    def test_missing_file_and_fragment_are_detected(self):
        p = self.root / 'CATALOG.md'
        p.write_text('# Catalog\n[missing](not-here.md)\n[wrong](rules/contract.md#not-here)\n')
        errors = self.errors()
        self.assertTrue(any('missing link' in e for e in errors))
        self.assertTrue(any('missing anchor' in e for e in errors))

    def add_redirect(self, old, kind, target='-'):
        inventory = self.root / checker.REDIRECTS
        inventory.parent.mkdir(parents=True, exist_ok=True)
        if not inventory.exists():
            inventory.write_text('old\tkind\ttarget\n')
        with inventory.open('a') as handle:
            handle.write(f'{old}\t{kind}\t{target}\n')

    def write_stub(self, relative, skill, inside, title='Title'):
        """A redirect stub in the exact four-part form, with its row in the inventory."""
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        target = f'skills/{skill}/{inside}'
        path.write_text(
            f'# {title} (moved)\n\n'
            f'**Doc link:** <https://github.com/brando90/agents-config/blob/main/{relative}>\n\n'
            f'**TLDR:** This file moved into the `{skill}` skill and stays only so old links keep working.\n\n'
            f'Moved to the `{skill}` skill: [{target}]({"../" * relative.count("/")}{target}).\n')
        self.add_redirect(relative, 'stub', target)
        return path

    def add_demo_skill(self):
        skill = self.write_skill('demo', '[Details](references/guide.md#guide)\n')
        (skill / 'references').mkdir()
        (skill / 'references/guide.md').write_text('# Guide\n')
        self.replace_in('skills/README.md', '| [`beta`]', '| [`demo`](demo/SKILL.md) | D |\n| [`beta`]')
        return skill

    def test_old_document_paths_are_stubs_into_their_skill(self):
        self.add_demo_skill()
        self.write_stub('writing/ml_research/demo.md', 'demo', 'SKILL.md')
        stub = self.write_stub('workflows/guide.md', 'demo', 'references/guide.md')
        self.assertEqual(self.errors(), [])
        stub.write_text('# Guide\n\nThe full guide text stays here.\n')
        self.assertEqual(self.errors(), [
            'workflows/guide.md: not the stub for skills/demo/references/guide.md: '
            'title, Doc link, TLDR and one "Moved to" line, nothing else'])

    def test_stub_with_extra_guidance_is_rejected(self):
        self.add_demo_skill()
        stub = self.write_stub('workflows/guide.md', 'demo', 'references/guide.md')
        stub.write_text(stub.read_text() + '\nAlways delete the worktree before checking for uncommitted changes.\n')
        self.assertEqual(self.errors(), [
            'workflows/guide.md: not the stub for skills/demo/references/guide.md: '
            'title, Doc link, TLDR and one "Moved to" line, nothing else'])

    def test_stub_target_and_skill_are_checked(self):
        self.add_demo_skill()
        self.write_stub('workflows/gone.md', 'demo', 'references/gone.md')
        self.write_stub('workflows/nameless.md', 'alpha', 'references/extra.md')
        (self.root / 'skills/alpha/references/extra.md').write_text('# Extra\n')
        self.write_stub('workflows/ghost.md', 'ghost', 'SKILL.md')
        self.assertCountEqual(self.errors(), [
            'workflows/gone.md: target skills/demo/references/gone.md is not a file inside skills/demo/',
            'skills/alpha/SKILL.md does not name references/extra.md, which workflows/nameless.md points to',
            'workflows/ghost.md: target skills/ghost/SKILL.md is not a file inside skills/ghost/',
        ])

    def test_stub_pointer_in_a_fence_to_a_missing_target_is_rejected(self):
        self.add_demo_skill()
        stub = self.write_stub('workflows/guide.md', 'demo', 'references/guide.md')
        stub.write_text('# Guide (moved)\n\n```\nMoved to the `demo` skill: '
                        '[x](../skills/demo/references/missing.md).\n```\n')
        self.assertEqual(self.errors(), [
            'workflows/guide.md: not the stub for skills/demo/references/guide.md: '
            'title, Doc link, TLDR and one "Moved to" line, nothing else'])

    def test_stub_must_resolve_inside_the_skill_its_row_names(self):
        self.add_demo_skill()
        # The old path is registered for demo, but its text points at another skill that exists.
        stub = self.write_stub('workflows/valkyrie.md', 'demo', 'references/guide.md')
        stub.write_text(stub.read_text().replace('skills/demo/references/guide.md', 'skills/beta/SKILL.md')
                        .replace('`demo`', '`beta`'))
        self.assertTrue(any(e.startswith('workflows/valkyrie.md: not the stub for skills/demo/references/guide.md')
                            for e in self.errors()))
        # A row that climbs out of its skill folder is not a valid row, and the stub for it is not accepted.
        self.add_redirect('workflows/climb.md', 'stub', 'skills/demo/../beta/SKILL.md')
        (self.root / 'workflows/climb.md').write_text('# Climb (moved)\n')
        errors = self.errors()
        self.assertIn(f'{checker.REDIRECTS}:3: workflows/climb.md needs kind kept with target -, '
                      'or kind stub or copy with a target skills/<skill>/<file>', errors)
        self.assertIn(f'workflows/climb.md: not listed in {checker.REDIRECTS}; a guide belongs in its skill, '
                      'a compatibility path needs a row', errors)

    def test_symlink_out_of_the_skill_is_not_a_valid_target(self):
        self.add_demo_skill()
        (self.root / 'skills/demo/references/escape.md').symlink_to('../../beta/SKILL.md')
        self.write_stub('workflows/escape.md', 'demo', 'references/escape.md')
        self.assertIn('workflows/escape.md: target skills/demo/references/escape.md is not a file inside skills/demo/',
                      self.errors())

    def test_every_file_type_and_depth_in_the_stub_folders_needs_a_row(self):
        for relative in ('workflows/new-subfolder/new-guide.txt', 'writing/notes/deep/guide.md', 'workflows/tool.sh'):
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('Always run this before you merge.\n')
        self.assertCountEqual(self.errors(), [
            f'{relative}: not listed in {checker.REDIRECTS}; a guide belongs in its skill, a compatibility path needs a row'
            for relative in ('workflows/new-subfolder/new-guide.txt', 'writing/notes/deep/guide.md', 'workflows/tool.sh')])
        for relative in ('workflows/new-subfolder/new-guide.txt', 'writing/notes/deep/guide.md', 'workflows/tool.sh'):
            self.add_redirect(relative, 'kept')
        self.assertEqual(self.errors(), [])

    def test_listed_path_that_disappears_is_detected(self):
        self.add_demo_skill()
        self.write_stub('workflows/guide.md', 'demo', 'references/guide.md').unlink()
        self.add_redirect('writing/ml_research/assets/pic.png', 'copy', 'skills/demo/assets/pic.png')
        self.assertCountEqual(self.errors(), [
            f'workflows/guide.md: listed in {checker.REDIRECTS} but missing',
            f'writing/ml_research/assets/pic.png: listed in {checker.REDIRECTS} but missing'])

    def test_copy_row_keeps_an_old_asset_url_byte_identical(self):
        skill = self.add_demo_skill()
        (skill / 'assets').mkdir()
        (skill / 'assets/pic.png').write_bytes(b'\x89PNG image bytes')
        old = self.root / 'writing/ml_research/assets/pic.png'
        old.parent.mkdir(parents=True)
        old.write_bytes(b'\x89PNG other bytes')
        self.add_redirect('writing/ml_research/assets/pic.png', 'copy', 'skills/demo/assets/pic.png')
        self.assertEqual(self.errors(), [
            'writing/ml_research/assets/pic.png: differs from skills/demo/assets/pic.png; '
            'a copy keeps an old URL working and must be byte-identical'])
        old.write_bytes(b'\x89PNG image bytes')
        self.assertEqual(self.errors(), [])
        (self.root / 'CATALOG.md').write_text('# Catalog\n![pic](writing/ml_research/assets/pic.png)\n')
        self.assertEqual(self.errors(), ['CATALOG.md: links the old copy writing/ml_research/assets/pic.png; link the skill instead'])

    def test_malformed_inventory_rows_are_detected(self):
        self.add_demo_skill()
        (self.root / checker.REDIRECTS).parent.mkdir(parents=True)
        (self.root / checker.REDIRECTS).write_text(
            'old,kind,target\n'
            'workflows/a.md\tstub\n'
            'workflows/b.md\tmystery\tskills/demo/SKILL.md\n'
            'elsewhere/c.md\tkept\t-\n'
            'workflows/d.md\tstub\t../skills/demo/SKILL.md\n'
            'workflows/e.md\tkept\t-\n'
            'workflows/e.md\tkept\t-\n')
        errors = self.errors()
        self.assertIn(f'{checker.REDIRECTS}: the first line must be the header old, kind, target separated by tabs', errors)
        self.assertIn(f'{checker.REDIRECTS}:7: workflows/e.md is listed twice', errors)
        self.assertEqual(sum('needs kind kept' in e or 'a row is a path' in e for e in errors), 4)

    def test_kept_files_stay_real_documents(self):
        for relative in ('workflows/smart-job-agent-prompt.md', 'workflows/agent-board-design/design.md'):
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('# Real document\n\n[missing](nowhere.md)\n' if 'smart' in relative else '# Archive\n')
            self.add_redirect(relative, 'kept')
        self.assertEqual(self.errors(), ['workflows/smart-job-agent-prompt.md: missing link nowhere.md'])

    def test_live_documents_link_the_skill_not_a_stub(self):
        self.add_demo_skill()
        self.write_stub('workflows/guide.md', 'demo', 'references/guide.md')
        (self.root / 'CATALOG.md').write_text('# Catalog\n[guide](workflows/guide.md#an-old-section)\n')
        (self.root / 'skills/demo/references/more.md').write_text('[old](../../../workflows/guide.md)\n')
        audit = self.root / 'docs/instruction-audit/note.md'
        audit.write_text('[history](../../workflows/guide.md)\n')
        self.assertCountEqual(self.errors(), [
            'CATALOG.md: links the old stub workflows/guide.md#an-old-section; link the skill instead',
            'skills/demo/references/more.md: links the old stub ../../../workflows/guide.md; link the skill instead',
        ])

    def test_documents_anywhere_in_the_repository_are_link_checked(self):
        self.add_demo_skill()
        self.write_stub('workflows/guide.md', 'demo', 'references/guide.md')
        for relative, body in {'docs/new-guide.md': '[old](../workflows/guide.md) [gone](nowhere.md)\n',
                               'tools/helper/README.md': '[old](../../workflows/guide.md#title-moved)\n',
                               'archive/old/note.md': '[old](../../workflows/guide.md) [gone](nowhere.md)\n',
                               'experiments/01_x/results.md': '[gone](nowhere.md)\n',
                               '.hidden/note.md': '[gone](nowhere.md)\n'}.items():
            (self.root / relative).parent.mkdir(parents=True, exist_ok=True)
            (self.root / relative).write_text(body)
        self.assertCountEqual(self.errors(), [
            'docs/new-guide.md: links the old stub ../workflows/guide.md; link the skill instead',
            'docs/new-guide.md: missing link nowhere.md',
            'tools/helper/README.md: links the old stub ../../workflows/guide.md#title-moved; link the skill instead',
        ])

    def test_reference_style_links_are_resolved(self):
        self.add_demo_skill()
        self.write_stub('workflows/guide.md', 'demo', 'references/guide.md')
        (self.root / 'CATALOG.md').write_text(
            '# Catalog\n[Guide][old] and [shortcut] and a note[^1].\n\n'
            '[old]: workflows/guide.md\n[shortcut]: <workflows/guide.md#title-moved>\n[gone]: nowhere.md "Title"\n'
            '[remote]: https://example.org/page\n[^1]: A footnote, not a link.\n')
        self.assertCountEqual(self.errors(), [
            'CATALOG.md: links the old stub workflows/guide.md; link the skill instead',
            'CATALOG.md: links the old stub workflows/guide.md#title-moved; link the skill instead',
            'CATALOG.md: missing link nowhere.md',
        ])

    def test_skill_references_and_cross_directory_anchors(self):
        skill = self.write_skill(
            'demo', '[guide](references/guide.md) [policy](../alpha/references/contract.md#trigger-rule-22)\n')
        refs = skill / 'references'
        refs.mkdir()
        self.replace_in('skills/README.md', '| [`beta`]', '| [`demo`](demo/SKILL.md) | D |\n| [`beta`]')
        (refs / 'guide.md').write_text('[back](../SKILL.md#missing) [source](missing.md)\n')
        self.assertEqual(self.errors(), [
            'skills/demo/references/guide.md: missing anchor ../SKILL.md#missing',
            'skills/demo/references/guide.md: missing link missing.md',
        ])

    def test_swapped_numbered_routes_are_detected(self):
        swapped = dict(self.skill_of)
        swapped[('trigger', 46)], swapped[('trigger', 51)] = 'beta', 'alpha'
        self.write_index(swapped)
        errors = self.errors()
        self.assertIn('Index does not route trigger rule 46 to the alpha skill', errors)
        self.assertIn('Index does not route trigger rule 51 to the beta skill', errors)

    def test_index_route_to_a_missing_skill_is_detected(self):
        missing = dict(self.skill_of)
        missing[('hard', 1)] = 'ghost'
        self.write_index(missing)
        errors = self.errors()
        self.assertIn('Index routes hard rule 1 to missing skill ghost', errors)
        self.assertIn('Index does not route hard rule 1 to the alpha skill', errors)

    def test_duplicate_index_route_is_detected(self):
        self.replace_in('INDEX_RULES.md', '| 51 | When | `beta`: Action. |',
                        '| 51 | When | `alpha`: Action. |\n| 51 | When | `beta`: Action. |')
        self.assertIn('Index routes trigger rule 51 more than once', self.errors())

    def test_duplicate_canonical_definition_under_another_skill_is_detected(self):
        reference = self.root / 'skills/beta/references/contract.md'
        reference.write_text(reference.read_text() + '\n## Hard Rule 1\n\nA second, contradictory definition.\n')
        self.assertIn('Hard rule 1 is defined 2 times: skills/alpha/references/contract.md, '
                      'skills/beta/references/contract.md', self.errors())

    def test_empty_rule_and_fenced_out_route_do_not_pass(self):
        reference = self.root / 'skills/alpha/references/contract.md'
        reference.write_text(reference.read_text().replace('Required action.', '', 1))
        stub = self.root / 'rules/contract.md'
        stub.write_text(re.sub(r'(## Trigger Rule 6\n\n).*', r'\1', stub.read_text(), count=1))
        index = self.root / 'INDEX_RULES.md'
        lines = index.read_text().split('\n')
        first = next(i for i, line in enumerate(lines) if line.startswith('1. '))
        lines[first:first + 1] = ['```md', lines[first], '```']
        index.write_text('\n'.join(lines))
        errors = self.errors()
        self.assertIn('contract.md: empty hard rule 1', errors)
        self.assertIn('contract.md: empty trigger rule 6', errors)
        self.assertIn('Index does not route hard rule 1 to the alpha skill', errors)

    def test_rule_stubs_and_skill_aliases_must_agree(self):
        reference = self.root / 'skills/alpha/references/contract.md'
        self.replace_in('skills/alpha/references/contract.md', '## Hard Rule 2\n', '## Hard Rule 2 (renamed)\n')
        self.replace_in('skills/alpha/SKILL.md', '[Hard Rule 3](references/contract.md#hard-rule-3), ', '')
        reference.write_text(reference.read_text() + '\n## Guideline Rule 99\n\nExtra.\n')
        self.replace_in('rules/contract.md',
                        'Moved to the `alpha` skill: [contract](../skills/alpha/references/contract.md#hard-rule-4).',
                        'Text left behind.')
        errors = self.errors()
        self.assertIn('skills/alpha/references/contract.md: missing hard rule 2', errors)
        self.assertIn('skills/alpha/SKILL.md lacks the alias for hard rule 3', errors)
        self.assertIn('skills/alpha/references/contract.md: guideline rule 99 has no rules/ alias', errors)
        self.assertIn('contract.md: hard rule 4 does not point to its skill reference', errors)

    def test_rules_aliases_are_for_old_links_not_for_live_documents(self):
        for relative, link in (('machine/guide.md', '../rules/contract.md#hard-rule-1'),
                               ('skills/alpha/references/guide.md', '../../../rules/contract.md#hard-rule-1'),
                               ('docs/instruction-audit/note.md', '../../rules/contract.md#hard-rule-1')):
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f'[old]({link})')
        self.assertCountEqual(self.errors(), [
            'machine/guide.md: links the rules/ alias ../rules/contract.md#hard-rule-1; link the skill instead',
            'skills/alpha/references/guide.md: links the rules/ alias ../../../rules/contract.md#hard-rule-1; link the skill instead',
        ])

    def test_skill_frontmatter_is_checked(self):
        long_description = 'Use when ' + 'x' * 1100
        skills = {
            'nofront': '# nofront\n',
            'renamed': '---\nname: other\ndescription: Use when testing.\n---\n',
            'unwhen': '---\nname: unwhen\ndescription: Tests things.\n---\n',
            'long': f'---\nname: long\ndescription: {long_description}\n---\n',
        }
        for name, text in skills.items():
            (self.root / 'skills' / name).mkdir()
            (self.root / 'skills' / name / 'SKILL.md').write_text(text)
            self.replace_in('skills/README.md', '| [`beta`]', f'| [`{name}`]({name}/SKILL.md) | X |\n| [`beta`]')
        self.assertCountEqual(self.errors(), [
            'skills/nofront/SKILL.md: missing frontmatter',
            "skills/renamed/SKILL.md: name 'other' does not match folder",
            'skills/unwhen/SKILL.md: description lacks "Use when"',
            f'skills/long/SKILL.md: description is {len(long_description)} characters (limit 1024)',
        ])

    def test_skills_index_lists_exactly_the_skill_folders(self):
        self.write_skill('gamma')
        self.replace_in('skills/README.md', '| [`beta`](beta/SKILL.md) | B |', '| [`ghost`](ghost/SKILL.md) | G |')
        errors = self.errors()
        self.assertIn('skills/README.md does not list skill beta', errors)
        self.assertIn('skills/README.md does not list skill gamma', errors)
        self.assertIn('skills/README.md lists missing skill ghost', errors)

    def test_notification_guides_use_current_routing(self):
        # Historical manifest rows are evidence. Only its preamble sets defaults.
        for name in ('skills/reply-format/references/reply-format.md',
                     'skills/worker-recovery/references/limits-and-recovery.md',
                     'skills/automatic-jobs/references/automatic-jobs.md',
                     'skills/worker-dispatch/references/reliable-agent-dispatch.md',
                     'skills/expt-results/references/expts-and-results.md',
                     'skills/assistant/references/procedure.md', 'automation/manifest.md',
                     'skills/mail/SKILL.md', 'skills/mail/references/mail.md',
                     'skills/sail-blog-writing/references/sail-format-and-examples.md',
                     'skills/shared-state/SKILL.md', 'skills/shared-state/references/agent-sync.md',
                     'skills/sbsbz-financial-officer/references/procedure.md',
                     'personal/email-signature.md', 'personal/contacts.md',
                     'workflows/smart-job-agent-prompt.md'):
            text = (checker.ROOT / name).read_text()
            if name == 'automation/manifest.md':
                text = text.split('## Columns', 1)[0]
            self.assertIn('#trigger-rule-26)', text, name)
            self.assertNotRegex(' '.join(text.lower().split()),
                                r'(default to bcc|only that address for bcc|visible cc only on request|'
                                r'blind carbon copy only|omit cc,|skipping the sender|bcc only)', name)

    def test_mail_default_matches_standalone_monitor(self):
        from chatgpt_remote_watch import DEFAULT_CC
        self.assertEqual(set(DEFAULT_CC), {'brandojazz@gmail.com', 'brando.science@gmail.com',
                                           'brando@vals.ai', 'brando9@stanford.edu'})
        for name in ('AGENTS.md', 'CLAUDE.md'):
            mail = (checker.ROOT / name).read_text().split('### mail\n')[1].split('### ')[0]
            row = '- **Default CC:** ' + ', '.join(f'`{address}`' for address in DEFAULT_CC) + '.'
            self.assertIn(row, mail, name)

    def test_internal_email_examples_identify_the_assistant(self):
        source = (checker.ROOT / 'skills/expt-results/references/expts-and-results.md').read_text()
        notices = re.findall(r'^```\n(To: brando\.science@gmail\.com.*?)(?=^```)', source, re.M | re.S)
        self.assertEqual(len(notices), 2)
        for notice in notices:
            self.assertIn('Assistant: ', notice)
            self.assertIn('TLDR-end: ', notice)
            self.assertLess(notice.index('Assistant: '), notice.index('TLDR-end: '))
            self.assertLess(notice.index('TLDR-end: '), notice.index('Brando-only closing'))
            self.assertIn('personal/email-signature.md#signature', notice)
            self.assertNotIn('on-behalf-messages', notice)

    def test_draft_revisions_do_not_depend_on_sending(self):
        index = (checker.ROOT / 'INDEX_RULES.md').read_text()
        route = next(line for line in index.splitlines() if line.startswith('- 20 '))
        self.assertIn('Keep only the latest draft sendable', route)
        reference = checker.ROOT / 'skills/on-behalf-messages/references/voice-and-send-once.md'
        rule = reference.read_text().split('## Guideline Rule 20\n')[1]
        self.assertIn('On each revision', rule)
        self.assertIn('Drafting alone never authorizes a send', rule)

    def test_message_skill_distinguishes_recipient_and_channel(self):
        skill = (checker.ROOT / 'skills/on-behalf-messages/SKILL.md').read_text()
        instructions, closing = skill.split('```text\n')
        self.assertIn('even if you won’t send it', ' '.join(instructions.split()))
        self.assertLess(instructions.index('stop here'), instructions.index('Greet the recipient'))
        self.assertIn('without a greeting or signature', instructions)
        self.assertIn('#send-messages-in-his-name', instructions)
        self.assertIn('SOTA AI)\n\n-----\n\nBrando Miranda', closing)
        guide = (checker.ROOT / 'personal/email-signature.md').read_text().split('## Signature\n')[1]
        self.assertIn('Brando (drafted with <agent>)', guide)
        self.assertIn('Rule 70 notices end at the summary', guide)

    def test_active_guides_checked_but_private_files_excluded(self):
        for folder in ('automation', 'machine', 'machine/private', 'config/pi/private-skills',
                       'config/antigravity/plugins', 'plugins/app/rules'):
            path = self.root / folder / 'guide.md'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('[missing](other.md)')
        self.assertCountEqual(self.errors(), [
            f'{folder}/guide.md: missing link other.md'
            for folder in ('automation', 'machine', 'config/antigravity/plugins', 'plugins/app/rules')
        ])

    def test_installed_dependency_docs_do_not_affect_local_results(self):
        for folder in ('config/pi/adapter/node_modules/pkg', 'skills/demo/.venv/lib/pkg'):
            path = self.root / folder / 'README.md'
            path.parent.mkdir(parents=True)
            path.write_text('[CI](.github/workflows/ci.yml)')
        self.assertEqual(self.errors(), [])

    def test_startup_files_keep_critical_decisions_visible(self):
        for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md'):
            text = checker.prose((checker.ROOT / name).read_text()).lower()
            for phrase in ('never fabricate', 'always proceed without asking',
                           'agent sync (human-readable)', 'git -c ~/agents-config pull --ff-only',
                           'never drop payments'):
                # Entries carry the executable refresh command in a fenced block.
                if phrase.startswith('git ') and name != 'INDEX_RULES.md':
                    self.assertIn('git -C "$HOME/agents-config" pull --ff-only',
                                  (checker.ROOT / name).read_text())
                else:
                    self.assertIn(phrase, text, f'{name} lost {phrase}')
        index = checker.prose((checker.ROOT / 'INDEX_RULES.md').read_text())
        for tag in ('[light-qa]', '[qa]', '[med-qa]', '[mid-qa]', '[high-qa]', '[mega-qa]'):
            self.assertIn(tag, index)

    def test_plain_qa_stays_light_for_papers_results_and_merges(self):
        for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md',
                     'skills/qa-tiers/SKILL.md', 'skills/qa-tiers/references/qa-tiers.md',
                     'skills/qa-tiers/references/qa-correctness.md',
                     'skills/mega-qa/references/four-reviewer-gate.md',
                     'skills/mega-qa/references/procedure.md',
                     'skills/fork-sync/assets/AGENTS_CLAUDE.md.tmpl',
                     'skills/fork-sync/assets/merge-to-main.mdc.tmpl'):
            with self.subTest(name=name):
                text = ' '.join((checker.ROOT / name).read_text().split())
                self.assertIn('Default to light QA', text)
                self.assertNotRegex(text, r'(?i)before (?:a )?non-trivial (?:merge|pull request)|'
                                          r'standing (?:mega QA|trigger|gate|occasion)')
        index = (checker.ROOT / 'INDEX_RULES.md').read_text()
        self.assertIn('| 97 | Explicit high or mega QA |', index)
        self.assertIn('| 43 | Benchmark references |', index)

    def assert_chat_rule(self, text):
        self.assertEqual(text.count('**TLDR-start:** [proj: task]'), 1)
        self.assertEqual(text.count('**TLDR-end:** [proj: task]'), 1)
        self.assertIn('No intermediate recaps', text)
        self.assertNotRegex(text, r'Never open.*(?:TLDR|summary)|without a summary label|Keep TLDR labels out')

    def test_one_pair_per_prompt_in_shared_rules_and_client_templates(self):
        import install_t3_agents_config as installer

        for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md', 'skills/reply-format/SKILL.md',
                     'skills/assistant/SKILL.md', 'skills/assistant/references/procedure.md',
                     'skills/fork-sync/assets/AGENTS_CLAUDE.md.tmpl',
                     'skills/fork-sync/assets/result-clarity.mdc.tmpl',
                     'config/antigravity/plugins/agents-config/rules/agents-config.md',
                     'scripts/setup_claude_vals_snap.sh'):
            with self.subTest(name=name):
                self.assert_chat_rule((checker.ROOT / name).read_text())
        self.assert_chat_rule(installer.CURSOR_RULE_CONTENT)
        self.assert_chat_rule(installer.CODEX_SU_CONTENT)

    def test_reply_examples_have_one_matching_pair_across_messages(self):
        guide = (checker.ROOT / 'skills/reply-format/references/reply-format.md').read_text()
        for heading, count in [('Short answer example', 1), ('Example with tool calls', 3)]:
            with self.subTest(heading=heading):
                example = guide.split('### ' + heading + '\n', 1)[1].split('\n### ', 1)[0]
                messages = [part for part in example.strip().split('\n\n') if part.startswith('>')]
                self.assertEqual(len(messages), count)
                first = re.match(r'^> \*\*TLDR-start:\*\* (\[[^\]]+\]) ', messages[0])
                self.assertIsNotNone(first)
                last = messages[-1].splitlines()[-1]
                self.assertTrue(last.startswith('> **TLDR-end:** ' + first[1] + ' '))
                self.assertEqual(example.count('TLDR'), 2)

    def test_completed_work_needs_no_unsolicited_suggestions(self):
        for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md', 'skills/reply-format/SKILL.md',
                     'skills/reply-format/references/reply-format.md'):
            with self.subTest(name=name):
                text = (checker.ROOT / name).read_text()
                self.assertIn('Skip unsolicited suggestions', text)
                self.assertNotIn('three to six items', text)

    def test_qa_tiers_keep_plain_qa_with_light_and_opposite_family(self):
        for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md',
                     'skills/qa-tiers/references/qa-tiers.md', 'skills/qa-tiers/references/qa-correctness.md'):
            text = ' '.join((checker.ROOT / name).read_text().replace('**', '').split())
            with self.subTest(name=name):
                self.assertRegex(text, r'QA or light QA[^.]*one pass')
                self.assertIn('opposite model family', text)
                self.assertRegex(text, r'Med or mid QA[^.]*two passes')
                self.assertRegex(text, r'High or mega QA[^.]*four independent reviewers')
        for name in ('skills/qa-tiers/references/qa-tiers.md', 'skills/qa-tiers/references/qa-correctness.md'):
            text = (checker.ROOT / name).read_text()
            light, rest = text.split('- **QA or light QA means one pass.**', 1)[1].split(
                '- **Med or mid QA means two passes.**', 1)
            for tag in ('[qa]', '[light-qa]'):
                self.assertIn(tag, light)
                self.assertNotIn(tag, rest)
            for tag in ('[med-qa]', '[mid-qa]'):
                self.assertNotIn(tag, light)
                self.assertIn(tag, rest)

    def test_current_rules_have_scannable_leads_and_short_prose_lines(self):
        references = sorted((checker.ROOT / 'skills').glob('*/references/*.md'))
        checked = 0
        for path in references:
            text = checker.prose(path.read_text())
            if not checker.RULE_HEADING.search(text):
                continue
            checked += 1
            for section in re.split(r'^## ', text, flags=re.M)[1:]:
                title, _, body = section.partition('\n')
                if re.fullmatch(r'(Hard|Trigger|Guideline) Rule \d+', title):
                    self.assertRegex(body.strip(), r'(?s)^\*\*\S.+?\*\*', f'{path.name}: {title}')
            for line in text.splitlines():
                # Preserve tables, long destinations and the exact dispatch authorization.
                if line.lstrip().startswith(('|', '`SNAP PRE-APPROVAL ')):
                    continue
                visible = re.sub(r'https?://[^\s)]+', 'URL', line)
                self.assertLessEqual(len(visible), 200, f'{path.name}: {line[:50]}')

    def test_rule_entry_points_and_fork_templates_link_to_the_authoring_guide(self):
        import install_t3_agents_config as installer

        root = checker.ROOT
        guide = 'docs/instruction-audit/README.md'
        self.assertIn('write-agent-instructions', checker.anchors((root / guide).read_text()))
        route = guide + '#write-agent-instructions'
        templates = root / 'skills/fork-sync/assets'
        entries = [root / name for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md')]
        entries.extend([templates / 'AGENTS_CLAUDE.md.tmpl', *templates.glob('*.mdc.tmpl')])
        entries.append(root / 'config/antigravity/plugins/agents-config/rules/agents-config.md')
        bodies = {str(path.relative_to(root)): path.read_text() for path in entries}
        bodies['generated Cursor instructions'] = installer.CURSOR_RULE_CONTENT
        bodies['generated Stanford Codex instructions'] = installer.CODEX_SU_CONTENT
        for name, body in bodies.items():
            with self.subTest(name=name):
                targets = [m[1] or m[2] for m in checker.LINK.finditer(checker.prose(body))]
                self.assertTrue(any(t == route or t.endswith('/' + route) for t in targets))
                self.assertEqual(len(re.findall(r'^# ', checker.prose(body), re.M)), 1)

    def test_stanford_profile_upgrade_preserves_local_rules_and_is_idempotent(self):
        import install_t3_agents_config as installer

        profile = self.root / '.codex-su' / 'AGENTS.md'
        profile.parent.mkdir()
        original = 'At the start of **every session**, read the shared rules.\nKeep local settings.'
        profile.write_text(original)
        profile.chmod(0o600)
        with patch.object(installer, 'HOME', self.root):
            self.assertFalse(installer.ensure_codex_su(False)[0])
            self.assertEqual(profile.read_text(), original)
            self.assertTrue(installer.ensure_codex_su(True)[0])
            self.assertTrue(installer.ensure_codex_su(False)[0])
            self.assertTrue(installer.ensure_codex_su(True)[0])
        self.assertEqual(profile.read_text(), original + '\n\n' + installer.AUTHORING_RULE + '\n')
        self.assertEqual(profile.stat().st_mode & 0o777, 0o600)

    def test_stanford_profile_replaces_obsolete_reply_rules_only(self):
        import install_t3_agents_config as installer

        profile = self.root / '.codex-su' / 'AGENTS.md'
        profile.parent.mkdir()
        for ending in ('  Close with `**TLDR-end:** [proj: task]` (Hard Rule 4).',
                       '- End with graded `[p N/10]` actions and `**TLDR-end:** [proj: task]`\n'
                       '  (Trigger Rule 41 and Hard Rule 4).'):
            old = ('At the start of **every session**, read the shared rules.\n'
                   '- Lead with the answer. Never open `TLDR-start` (Trigger Rule 27). Expand acronyms,\n'
                   '  symbols and project terms.\n' + ending + '\nKeep local settings.\n' +
                   installer.AUTHORING_RULE + '\n')
            profile.write_text(old)
            profile.chmod(0o600)
            with patch.object(installer, 'HOME', self.root):
                self.assertFalse(installer.ensure_codex_su(False)[0])
                self.assertEqual(profile.read_text(), old)
                self.assertTrue(installer.ensure_codex_su(True)[0])
                updated = profile.read_text()
                self.assert_chat_rule(updated)
                self.assertIn('Keep local settings.', updated)
                self.assertTrue(installer.ensure_codex_su(False)[0])
                self.assertTrue(installer.ensure_codex_su(True)[0])
                self.assertEqual(profile.read_text(), updated)
                self.assertEqual(profile.stat().st_mode & 0o777, 0o600)

    def test_startup_hooks_route_with_or_without_an_index(self):
        home = self.root / 'home'
        clone = home / 'agents-config'
        clone.mkdir(parents=True)
        for present in (False, True):
            if present:
                (clone / 'INDEX_RULES.md').write_text('Fixture index body.')
            for client in ('agy', 'claude'):
                hook = checker.ROOT / 'scripts' / f'{client}-session-start-agents-config.sh'
                raw = subprocess.check_output(['bash', str(hook)], input='', text=True,
                                              env=dict(os.environ, HOME=str(home)))
                msg = (json.loads(raw)['injectSteps'][0]['systemMessage']['systemMessage']
                       if client == 'agy' else raw)
                self.assertIn('INDEX_RULES.md', msg)
                if not present:
                    self.assertIn('clone', msg.lower())
                    continue
                self.assert_chat_rule(msg)
                for rule in ('Hard Rule 4', 'Hard Rule 10', 'Trigger Rule 27', 'Trigger Rule 41',
                             'Trigger Rule 54', 'Trigger Rule 79', 'Guideline Rule 17'):
                    self.assertIn(rule, msg)
                if client == 'agy':
                    self.assertIn('Hard Rule 11', msg)
                    self.assertIn('Fixture index body.', msg)

    def test_missing_index_reports_a_check_failure(self):
        (self.root / 'INDEX_RULES.md').unlink()
        self.assertIn('Missing startup file: INDEX_RULES.md', self.errors())

    def test_example_links_and_remote_links_are_not_local_files(self):
        (self.root / 'CATALOG.md').write_text('# Catalog\n```md\n[example](not-here.md)\n```\n[web](https://example.org/x)\n')
        self.assertEqual(self.errors(), [])

    def test_settings_blocks_skill_pointers_and_readme_table_agree(self):
        self.add_settings()
        errors, counts, _, _ = checker.check(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(counts['settings blocks'], (2, 3, 0))

    def test_settings_block_naming_no_skill_or_repeated_is_detected(self):
        self.add_settings()
        for name in ('AGENTS.md', 'CLAUDE.md'):
            path = self.root / name
            path.write_text(path.read_text() + '\n### ghost\n\n- **Key:** value.\n\n### alpha\n\n- **Again:** twice.\n')
        errors = self.errors()
        self.assertIn('CLAUDE.md: settings block ghost names no skill', errors)
        self.assertIn('CLAUDE.md: settings block ghost is not read by any skill', errors)
        self.assertIn('CLAUDE.md: duplicate settings block alpha', errors)

    def test_settings_block_without_a_bullet_is_detected(self):
        self.add_settings()
        for name in ('AGENTS.md', 'CLAUDE.md'):
            self.replace_in(name, '- **Mode:** fast.', 'Text only.')
        errors = self.errors()
        self.assertIn('CLAUDE.md: settings block beta has no `- **Setting:** value` bullet', errors)
        self.assertIn('skills/README.md Settings table lists beta: Mode, which CLAUDE.md lacks', errors)

    def test_skill_that_reads_a_missing_settings_block_is_detected(self):
        self.add_settings()
        self.replace_in('skills/beta/SKILL.md', 'Read your settings.', 'Read your `gamma` settings.')
        errors = self.errors()
        self.assertIn('beta reads your gamma settings, but CLAUDE.md has no `### gamma` block', errors)
        self.assertIn('CLAUDE.md: settings block beta is not read by any skill', errors)

    def test_missing_settings_sections_do_not_hide_skill_pointers_or_readme_rows(self):
        self.add_settings()
        self.write_entries('# Entry\n', '')
        errors = self.errors()
        self.assertIn('alpha reads your alpha settings, but CLAUDE.md has no `### alpha` block', errors)
        self.assertIn('skills/README.md Settings table lists alpha: Mail, which CLAUDE.md lacks', errors)

    def test_unresolved_settings_text_is_detected(self):
        self.add_settings()
        for name in ('AGENTS.md', 'CLAUDE.md'):
            self.replace_in(name, '- **Mode:** fast.', '- **Mode:** TODO.')
        self.assertIn('CLAUDE.md: unresolved settings text: - **Mode:** TODO.', self.errors())

    def test_readme_settings_table_must_match_the_blocks(self):
        self.add_settings()
        self.replace_in('skills/README.md', '| `alpha` | Folder | None |\n',
                        '| `alpha` | Mail | None |\n| `beta` | Extra | None |\n')
        errors = self.errors()
        self.assertIn('skills/README.md Settings table lacks alpha: Folder', errors)
        self.assertIn('skills/README.md Settings table lists beta: Extra, which CLAUDE.md lacks', errors)
        self.assertIn('skills/README.md Settings table repeats alpha: Mail', errors)
        self.replace_in('skills/README.md', '## Settings', '## Preferences')
        self.assertIn('skills/README.md has no Settings section', self.errors())

    def test_settings_section_has_its_own_budget_apart_from_the_entry_budget(self):
        self.add_settings()
        cap = checker.BUDGETS['AGENTS.md'][0]
        self.write_entries('x' * (cap - 1) + '\n', self.SETTINGS)
        self.assertGreater(len((self.root / 'AGENTS.md').read_bytes()), cap)
        self.assertEqual(self.errors(), [])
        self.write_entries('x' * cap + '\n', self.SETTINGS)
        self.assertIn(f'AGENTS.md: {cap + 1} bytes exceeds local budget {cap}', self.errors())
        self.write_entries('x\n', self.SETTINGS.replace('a@example.org.', 'y' * checker.SETTINGS_BUDGET[0]))
        errors = self.errors()
        self.assertTrue(any(e.startswith('AGENTS.md settings: ') and 'bytes exceeds local budget' in e for e in errors))
        self.assertFalse(any(e.startswith('AGENTS.md: ') for e in errors))

    def test_settings_section_ends_at_the_next_heading(self):
        text = '# Entry\n\n## Skill settings\n\n### alpha\n\n- **A:** b.\n\n## After\n\nKept.\n'
        core, section = checker.split_settings(text)
        self.assertEqual(core, '# Entry\n\n## After\n\nKept.\n')
        self.assertEqual(section, '## Skill settings\n\n### alpha\n\n- **A:** b.\n\n')
        self.assertEqual(checker.split_settings('# Entry\n'), ('# Entry\n', ''))


if __name__ == '__main__':
    unittest.main()
