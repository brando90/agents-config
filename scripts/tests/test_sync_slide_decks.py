"""TLDR (too long; didn't read): freshness regressions using temporary repositories.

All renderer invocations are simulated; no installed presentation app is launched.
"""

import contextlib
import io
import multiprocessing
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import _path  # noqa: F401  (puts scripts/ on sys.path)
import sync_slide_decks as sync


SCRIPT = Path(sync.__file__).resolve()


def write_deck(path, text="first version"):
    with zipfile.ZipFile(path, "w") as deck:
        deck.writestr(
            "ppt/presentation.xml",
            f'<p:presentation xmlns:p="{sync.NS["p"]}"/>',
        )
        deck.writestr(
            "ppt/slides/slide1.xml",
            f'<p:sld xmlns:p="{sync.NS["p"]}" xmlns:a="{sync.NS["a"]}">'
            f'<p:cSld><p:spTree><p:sp><p:txBody><a:p><a:r><a:t>{text}</a:t>'
            '</a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>',
        )


class FreshnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="slide-gate-test-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.git("init", "-q")
        self.deck = self.root / "Talk — unusual (name) .pptx"
        write_deck(self.deck)
        self.pdf = sync.expected_derivatives(self.deck)["pdf"]
        self.md = sync.expected_derivatives(self.deck)["md"]
        self.pdf.write_bytes(b"%PDF-1.4\nfixture\n%%EOF\n")
        digest = sync.sha256_of(self.deck)
        self.md.write_text(sync.pptx_to_markdown(self.deck, digest), encoding="utf-8")
        sync.save_manifest(self.root, {
            "decks": {self.deck.name: {
                "source_sha256": digest,
                "derivatives": {
                    path.name: {"sha256": sync.sha256_of(path), "kind": kind}
                    for kind, path in sync.expected_derivatives(self.deck).items()
                },
            }},
        })
        self.git("add", ".")

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.root), "-c", "core.hooksPath=/dev/null", *args],
            capture_output=True, text=True, check=True,
        )

    def cli(self, *args, env=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], cwd=self.root,
            capture_output=True, text=True, env=env,
        )

    def run_main(self, *args):
        original = Path.cwd()
        try:
            os.chdir(self.root)
            with mock.patch.object(sys, "argv", [str(SCRIPT), *args]), \
                    contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(io.StringIO()):
                return sync.main()
        finally:
            os.chdir(original)

    def test_baseline_worktree_and_index_pass(self):
        self.assertEqual(self.cli("--check").returncode, 0)
        self.assertEqual(self.cli("--check-staged").returncode, 0)

    def test_powerpoint_backup_tracks_only_the_export_and_uses_staged_policy(self):
        manifest = sync.load_manifest(self.root)
        manifest["decks"][self.deck.name]["backup_only"] = True
        sync.save_manifest(self.root, manifest)
        self.pdf.unlink()
        self.md.unlink()
        self.git("add", "-u", self.pdf.name, self.md.name)
        self.assertEqual(self.cli("--check-staged").returncode, 1)
        write_deck(self.deck, "new export")
        with mock.patch.object(sync, "find_soffice", return_value=None), \
                mock.patch.object(sys, "platform", "linux"):
            self.assertEqual(self.run_main("--force"), 0)
        self.assertFalse(self.pdf.exists())
        self.assertFalse(self.md.exists())
        self.assertEqual(self.cli("--check").returncode, 0)
        self.git("add", sync.MANIFEST_NAME, self.deck.name)
        self.assertEqual(self.cli("--check-staged").returncode, 0)
        self.md.write_text("obsolete", encoding="utf-8")
        self.git("add", self.md.name)
        self.assertEqual(self.cli("--check").returncode, 1)
        self.assertEqual(self.cli("--check-staged").returncode, 1)
        self.md.unlink()
        write_deck(self.deck, "changed without sync")
        self.git("add", "-u")
        self.assertEqual(self.cli("--check").returncode, 1)
        self.assertEqual(self.cli("--check-staged").returncode, 1)

    def replace_parts(self, updates):
        with zipfile.ZipFile(self.deck) as deck:
            parts = {name: deck.read(name) for name in deck.namelist()}
        parts.update(updates)
        with zipfile.ZipFile(self.deck, "w") as deck:
            for name, data in parts.items():
                deck.writestr(name, data)

    def test_unsupported_xml_roots_cannot_certify_empty_text(self):
        original = self.deck.read_bytes()
        for part, root in (("ppt/presentation.xml", "presentation"),
                           ("ppt/slides/slide1.xml", "sld")):
            with self.subTest(part=part):
                self.deck.write_bytes(original)
                self.replace_parts({part:
                    f'<p:{root} xmlns:p="http://purl.oclc.org/ooxml/presentationml/main"/>'})
                self.assertEqual(self.run_main("--md-only", "--force"), 3)
                self.assertEqual(self.cli("--check").returncode, 1)

    def test_declared_notes_cannot_be_silently_dropped(self):
        original = self.deck.read_bytes()
        for mode in ("missing", "external", "unsupported-root"):
            with self.subTest(mode=mode):
                self.deck.write_bytes(original)
                external = ' TargetMode="External"' if mode == "external" else ""
                parts = {"ppt/slides/_rels/slide1.xml.rels":
                    f'<Relationships xmlns="{sync.NS["rel"]}">'
                    f'<Relationship Id="notes" Type="{sync.NS["r"]}/notesSlide"'
                    f' Target="../notesSlides/notesSlide1.xml"{external}/></Relationships>'}
                if mode == "unsupported-root":
                    parts["ppt/notesSlides/notesSlide1.xml"] = '<unsupported-notes/>'
                self.replace_parts(parts)
                self.assertEqual(self.run_main("--md-only", "--force"), 3)
                self.assertEqual(self.cli("--check").returncode, 1)

    def test_absolute_slide_order_and_relative_speaker_notes_are_preserved(self):
        with zipfile.ZipFile(self.deck) as deck:
            second_slide = deck.read("ppt/slides/slide1.xml").replace(
                b"first version", b"second slide")
        self.replace_parts({
            "ppt/presentation.xml":
                f'<p:presentation xmlns:p="{sync.NS["p"]}" xmlns:r="{sync.NS["r"]}">'
                '<p:sldIdLst><p:sldId id="2" r:id="second"/>'
                '<p:sldId id="1" r:id="first"/></p:sldIdLst></p:presentation>',
            "ppt/_rels/presentation.xml.rels":
                f'<Relationships xmlns="{sync.NS["rel"]}">'
                '<Relationship Id="second" Target="/ppt/slides/slide2.xml"/>'
                '<Relationship Id="first" Target="slides/slide1.xml"/></Relationships>',
            "ppt/slides/slide2.xml": second_slide,
            "ppt/slides/_rels/slide2.xml.rels":
                f'<Relationships xmlns="{sync.NS["rel"]}">'
                f'<Relationship Id="notes" Type="{sync.NS["r"]}/notesSlide"'
                ' Target="../notesSlides/notesSlide1.xml"/></Relationships>',
            "ppt/notesSlides/notesSlide1.xml":
                f'<p:notes xmlns:p="{sync.NS["p"]}" xmlns:a="{sync.NS["a"]}">'
                '<p:cSld><p:spTree><p:sp><p:nvSpPr><p:nvPr><p:ph type="body"/>'
                '</p:nvPr></p:nvSpPr><p:txBody><a:p><a:r><a:t>Remember this note</a:t>'
                '</a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:notes>',
        })
        self.assertEqual(self.run_main("--md-only", "--force"), 0)
        text = self.md.read_text(encoding="utf-8")
        self.assertLess(text.index("second slide"), text.index("first version"))
        self.assertIn("> **Speaker notes:** Remember this note", text)

    def test_missing_or_modified_derivative_fails_both_gates(self):
        for path in (self.pdf, self.md):
            original = path.read_bytes()
            for replacement in (None, b"stale or truncated output"):
                with self.subTest(path=path.name, replacement=replacement):
                    if replacement is None:
                        path.unlink()
                    else:
                        path.write_bytes(replacement)
                    self.assertEqual(self.cli("--check").returncode, 1)
                    self.git("add", "-A")
                    self.assertEqual(self.cli("--check-staged").returncode, 1)
                    path.write_bytes(original)
                    self.git("add", "-A")

    def test_fresh_worktree_cannot_certify_different_staged_source(self):
        original = self.deck.read_bytes()
        write_deck(self.deck, "staged version")
        self.git("add", self.deck.name)
        self.deck.write_bytes(original)
        self.assertEqual(self.cli("--check").returncode, 0)
        self.assertEqual(self.cli("--check-staged").returncode, 1)

    def test_text_only_refresh_cannot_certify_old_pdf(self):
        write_deck(self.deck, "new text")
        self.assertEqual(self.cli("--md-only").returncode, 0)
        self.assertEqual(self.cli("--check").returncode, 1)
        self.git("add", "-A")
        self.assertEqual(self.cli("--check-staged").returncode, 1)

    def test_partial_or_writing_check_flags_are_rejected(self):
        for flag in ("--md-only", "--pdf-only", "--install-hook"):
            with self.subTest(flag=flag):
                self.assertEqual(self.cli("--check", flag).returncode, 2)
        self.assertFalse((self.root / ".git/hooks/pre-commit").exists())

    def test_unicode_rename_is_checked(self):
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "fixture")
        self.git("mv", self.deck.name, "Renamed — deck.pptx")
        self.assertEqual(self.cli("--check-staged").returncode, 1)

    def test_source_type_change_is_checked(self):
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "fixture")
        self.deck.unlink()
        self.deck.symlink_to("missing-source")
        self.git("add", self.deck.name)
        result = self.cli("--check-staged")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_corrupt_index_cannot_pass(self):
        bad_index = self.root / "bad-index"
        bad_index.write_bytes(b"not a git index")
        env = dict(os.environ, GIT_INDEX_FILE=str(bad_index))
        result = self.cli("--check-staged", env=env)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_last_recorded_source_disappearing_cannot_pass(self):
        self.deck.unlink()
        result = self.cli("--check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_unreadable_index_source_cannot_be_skipped(self):
        real_blob = sync.index_blob
        with mock.patch.object(sync, "index_blob", side_effect=lambda root, rel:
                               None if rel == self.deck.name else real_blob(root, rel)):
            problems, ran = sync.check_staged(self.root)
        self.assertTrue(ran)
        self.assertTrue(problems)

    def test_failed_libreoffice_output_is_not_published_or_certified(self):
        original = self.pdf.read_bytes()
        real_run = sync.subprocess.run

        def failed_renderer(cmd, **kwargs):
            if cmd[0] == "git":
                return real_run(cmd, **kwargs)
            outdir = Path(cmd[cmd.index("--outdir") + 1])
            (outdir / "partial.pdf").write_bytes(b"%PDF-1.4\ntruncated")
            return subprocess.CompletedProcess(cmd, 7, "", "render failed")

        with mock.patch.object(sync, "find_soffice", return_value="soffice"), \
                mock.patch.object(sync, "repo_root", return_value=self.root), \
                mock.patch.object(sync, "soffice_version", return_value="fixture"), \
                mock.patch.object(sync.subprocess, "run", side_effect=failed_renderer):
            self.assertEqual(self.run_main("--force"), 3)
        self.assertEqual(self.pdf.read_bytes(), original)
        self.assertEqual(self.cli("--check").returncode, 1)

    def test_failed_keynote_output_is_rejected(self):
        def failed_renderer(cmd, **kwargs):
            Path(cmd[-1]).write_bytes(b"%PDF-1.4\ntruncated")
            return subprocess.CompletedProcess(cmd, 7, "", "export failed")

        original_exists = Path.exists
        with mock.patch.object(sync.sys, "platform", "darwin"), \
                mock.patch.object(Path, "exists", lambda path:
                                  True if str(path) == "/Applications/Keynote.app"
                                  else original_exists(path)), \
                mock.patch.object(sync.subprocess, "run", side_effect=failed_renderer):
            with self.assertRaises(sync.DeckError):
                sync.render_pdf_keynote(self.deck, self.root / "failed.pdf")

    def test_renderer_timeout_invalidates_prior_record(self):
        with mock.patch.object(sync, "find_soffice", return_value="soffice"), \
                mock.patch.object(sync, "render_pdf", side_effect=
                                  subprocess.TimeoutExpired("soffice", 600)):
            self.assertEqual(self.run_main("--force"), 3)
        self.assertEqual(self.cli("--check").returncode, 1)

    def test_concurrent_generation_is_refused_and_lock_is_released(self):
        context = multiprocessing.get_context("fork")
        ready, release = context.Event(), context.Event()

        def worker():
            def render(deck, path, soffice):
                ready.set()
                if not release.wait(10):
                    raise RuntimeError("test did not release the simulated renderer")
                path.write_bytes(b"%PDF-1.4\nfixture\n%%EOF\n")
                return "fixture"
            with mock.patch.object(sync, "find_soffice", return_value="fixture"), \
                    mock.patch.object(sync, "render_pdf", side_effect=render):
                raise SystemExit(self.run_main("--force"))

        process = context.Process(target=worker)
        process.start()
        try:
            self.assertTrue(ready.wait(5), "worker did not reach its renderer")
            before = sync.manifest_path(self.root).read_bytes()
            result = self.cli("--md-only", "--force")
            self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
            self.assertIn("another slide synchronization", result.stderr)
            self.assertEqual(sync.manifest_path(self.root).read_bytes(), before)
            # Verification stays read-only and available while generation is busy.
            self.assertEqual(self.cli("--check").returncode, 0)
        finally:
            release.set()
            process.join(5)
            if process.is_alive():
                process.terminate()
                process.join(5)
        self.assertEqual(process.exitcode, 0)
        self.assertEqual(self.cli("--md-only", "--force").returncode, 0)
        self.assertEqual(self.cli("--check").returncode, 0)

    def test_source_edit_and_restore_cannot_certify_transient_content(self):
        original = self.deck.read_bytes()
        expected_digest = sync.sha256_bytes(original)

        def renderer(source, dest, soffice):
            self.assertEqual(source.parent, self.deck.parent)
            write_deck(self.deck, "transient edit during rendering")
            consumed_digest = sync.sha256_of(source)
            self.deck.write_bytes(original)
            dest.write_bytes(b"%PDF-1.4\n" + consumed_digest.encode() + b"\n%%EOF\n")
            return "fixture"

        with mock.patch.object(sync, "find_soffice", return_value="fixture"), \
                mock.patch.object(sync, "render_pdf", side_effect=renderer):
            self.assertEqual(self.run_main("--force"), 0)
        self.assertIn(expected_digest, self.pdf.read_text())
        self.assertTrue(self.md.read_text().startswith(f"# {self.deck.name} — slide text"))
        self.assertEqual(list(self.root.glob(".slide-source-*")), [])
        self.assertEqual(self.cli("--check").returncode, 0)
        self.git("add", "-A")
        self.assertEqual(self.cli("--check-staged").returncode, 0)

    def test_source_change_during_generation_reports_failure(self):
        def renderer(source, dest, soffice):
            write_deck(self.deck, "saved newer source")
            dest.write_bytes(b"%PDF-1.4\nfixture\n%%EOF\n")
            return "fixture"

        with mock.patch.object(sync, "find_soffice", return_value="fixture"), \
                mock.patch.object(sync, "render_pdf", side_effect=renderer):
            self.assertEqual(self.run_main("--force"), 3)
        self.assertEqual(list(self.root.glob(".slide-source-*")), [])
        self.assertEqual(self.cli("--check").returncode, 1)
        self.git("add", "-A")
        self.assertEqual(self.cli("--check-staged").returncode, 1)

    def test_hook_marker_after_exit_does_not_claim_wiring(self):
        hook = sync.hooks_dir(self.root) / "pre-commit"
        hook.write_text("#!/bin/sh\nexit 0\n" + sync.HOOK_DELEGATE, encoding="utf-8")
        original = hook.read_bytes()
        _, status = sync.install_hook(self.root)
        self.assertEqual(status, "manual")
        self.assertEqual(hook.read_bytes(), original)

    def test_managed_hook_remains_executable_on_reinstall(self):
        sync.install_hook(self.root)
        hook = sync.hooks_dir(self.root) / "pre-commit"
        hook.chmod(0o644)
        _, status = sync.install_hook(self.root)
        self.assertEqual(status, "already wired")
        self.assertTrue(os.access(hook, os.X_OK))

    def test_keynote_directory_packages_cannot_evade_either_gate(self):
        package = self.root / "Packaged Talk.key"
        (package / "Index").mkdir(parents=True)
        (package / "Index/Document.iwa").write_bytes(b"package fixture")
        self.git("add", "-A")
        for args in (("--check",), ("--check", package.name), ("--check-staged",)):
            with self.subTest(args=args):
                result = self.cli(*args)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("single-file", result.stderr)

    def test_keynote_package_change_alone_is_relevant_to_index_gate(self):
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "fixture")
        package = self.root / "Packaged Talk.key"
        package.mkdir()
        (package / "Document.iwa").write_bytes(b"package fixture")
        self.git("add", "-A")
        result = self.cli("--check-staged")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("single-file", result.stderr)


if __name__ == "__main__":
    unittest.main()
