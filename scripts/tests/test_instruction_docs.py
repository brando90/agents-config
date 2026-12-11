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
        detail, routes = [], []
        for kind, numbers in checker.EXPECTED.items():
            for number in sorted(numbers):
                detail.append(f'## {kind.title()} Rule {number}\n\nRequired action.\n')
                routes.append(f'[{kind} {number}](rules/contract.md#{kind}-rule-{number})')
        (self.root / 'rules/contract.md').write_text('\n'.join(detail))
        (self.root / 'INDEX_RULES.md').write_text('\n'.join(routes))
        (self.root / 'CATALOG.md').write_text('# Catalog\n')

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
        p.write_text('\n'.join(line for line in p.read_text().splitlines() if '#trigger-rule-43)' not in line))
        self.assertTrue(any('does not route' in e and '43' in e for e in self.errors()))

    def test_missing_file_and_fragment_are_detected(self):
        p = self.root / 'CATALOG.md'
        p.write_text('# Catalog\n[missing](not-here.md)\n[wrong](rules/contract.md#not-here)\n')
        errors = self.errors()
        self.assertTrue(any('missing link' in e for e in errors))
        self.assertTrue(any('missing anchor' in e for e in errors))

    def test_original_skill_url_keeps_the_same_text_and_link_target(self):
        skill = self.root / 'skills/write-intro'
        (skill / 'references').mkdir(parents=True)
        (skill / 'references/guide.md').write_text('# Guide\n')
        (skill / 'SKILL.md').write_text('# Intro\n[Details](references/guide.md#guide)\n')
        guide = self.root / 'writing/ml_research/write-intro.md'
        guide.parent.mkdir(parents=True)
        guide.write_text('# Intro\n[Details](../../skills/write-intro/references/guide.md#guide)\n')
        self.assertEqual(self.errors(), [])
        guide.write_text('# Stale intro\n')
        self.assertIn('writing/ml_research/write-intro.md differs from skills/write-intro/SKILL.md',
                      self.errors())

    def test_skill_references_and_cross_directory_anchors(self):
        skill = self.root / 'skills/demo'
        refs = skill / 'references'
        refs.mkdir(parents=True)
        (skill / 'SKILL.md').write_text(
            '[guide](references/guide.md) [policy](../../rules/contract.md#trigger-rule-22)\n')
        (refs / 'guide.md').write_text('[back](../SKILL.md#missing) [source](missing.md)\n')
        self.assertEqual(self.errors(), [
            'skills/demo/references/guide.md: missing anchor ../SKILL.md#missing',
            'skills/demo/references/guide.md: missing link missing.md',
        ])

    def test_swapped_numbered_routes_are_detected(self):
        p = self.root / 'INDEX_RULES.md'
        text = p.read_text().replace('[trigger 46]', '[46]').replace('[trigger 51]', '[51]')
        text = text.replace('#trigger-rule-46)', '#trigger-rule-TEMP)').replace('#trigger-rule-51)', '#trigger-rule-46)').replace('#trigger-rule-TEMP)', '#trigger-rule-51)')
        p.write_text(text)
        errors = self.errors()
        self.assertIn('Index label 46 points to trigger rule 51', errors)
        self.assertIn('Index label 51 points to trigger rule 46', errors)

    def test_empty_rule_and_fenced_out_route_do_not_pass(self):
        rule = self.root / 'rules/contract.md'
        rule.write_text(rule.read_text().replace('Required action.', '', 1))
        index = self.root / 'INDEX_RULES.md'
        first, rest = index.read_text().split('\n', 1)
        index.write_text(f'```md\n{first}\n```\n{rest}')
        errors = self.errors()
        self.assertIn('contract.md: empty hard rule 1', errors)
        self.assertIn('Index does not route to rules/contract.md#hard-rule-1', errors)

    def test_notification_guides_use_current_routing(self):
        # Historical manifest rows are evidence. Only its preamble sets defaults.
        for name in ('rules/responses.md', 'rules/workers.md', 'rules/automation.md',
                     'workflows/reliable-agent-dispatch.md', 'workflows/expts-and-results.md',
                     'skills/assistant/references/procedure.md', 'automation/manifest.md'):
            text = (checker.ROOT / name).read_text()
            if name == 'automation/manifest.md':
                text = text.split('## Columns', 1)[0]
            self.assertIn('#trigger-rule-26)', text, name)
            self.assertNotRegex(' '.join(text.lower().split()), r'(all four inboxes|email both inboxes)', name)
            if name in ('rules/automation.md', 'skills/assistant/references/procedure.md', 'automation/manifest.md'):
                self.assertNotIn('brandojazz@gmail.com', text, name)

    def test_internal_email_examples_identify_the_assistant(self):
        source = (checker.ROOT / 'workflows/expts-and-results.md').read_text()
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
        route = next(line for line in index.splitlines() if '#guideline-rule-20)' in line)
        self.assertIn('Keep only the latest draft sendable', route)
        rule = (checker.ROOT / 'rules/responses.md').read_text().split('## Guideline Rule 20\n')[1]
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
        for folder in ('workflows', 'machine', 'machine/private', 'config/pi/private-skills',
                       'config/antigravity/plugins', 'plugins/app/rules'):
            path = self.root / folder / 'guide.md'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('[missing](other.md)')
        self.assertCountEqual(self.errors(), [
            f'{folder}/guide.md: missing link other.md'
            for folder in ('workflows', 'machine', 'config/antigravity/plugins', 'plugins/app/rules')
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
                           'agent sync (human-readable)', 'git -c ~/agents-config pull --ff-only'):
                # Entries carry the executable refresh command in a fenced block.
                if phrase.startswith('git ') and name != 'INDEX_RULES.md':
                    self.assertIn('git -C "$HOME/agents-config" pull --ff-only',
                                  (checker.ROOT / name).read_text())
                else:
                    self.assertIn(phrase, text, f'{name} lost {phrase}')
        index = checker.prose((checker.ROOT / 'INDEX_RULES.md').read_text())
        for tag in ('[light-qa]', '[qa]', '[med-qa]', '[mid-qa]', '[high-qa]', '[mega-qa]'):
            self.assertIn(tag, index)

    def test_qa_tiers_keep_plain_qa_with_light_and_opposite_family(self):
        for name in ('AGENTS.md', 'CLAUDE.md', 'INDEX_RULES.md',
                     'rules/safety-and-models.md', 'workflows/qa-correctness.md'):
            text = ' '.join((checker.ROOT / name).read_text().replace('**', '').split())
            with self.subTest(name=name):
                self.assertRegex(text, r'QA or light QA[^.]*one pass')
                self.assertIn('opposite model family', text)
                self.assertRegex(text, r'Med or mid QA[^.]*two passes')
                self.assertRegex(text, r'High or mega QA[^.]*four independent reviewers')
        for name in ('rules/safety-and-models.md', 'workflows/qa-correctness.md'):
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
        for path in sorted((checker.ROOT / 'rules').glob('*.md')):
            text = checker.prose(path.read_text())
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


if __name__ == '__main__':
    unittest.main()
