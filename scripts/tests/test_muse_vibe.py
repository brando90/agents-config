"""Offline tests for the user-scoped Muse Code and Mistral Vibe setup command."""

from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import unittest


class StartupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.bin = self.home / ".local/bin"
        self.bin.mkdir(parents=True)
        self.script = self.home / "muse_vibe.sh"
        shutil.copyfile(Path(__file__).resolve().parents[1] / self.script.name, self.script)
        self.stub(self.home / "install_muse_cli.sh", """
test "$MUSE_NO_AUTO_UPDATE" = 1 && test "$MUSE_LOGIN" = 0 || exit 9
if [[ "$1" == --install ]]; then
  echo muse >> "$HOME/installed"
  cp "$HOME/provider" "$MUSE_INSTALL_DIR/muse"
fi
"$MUSE_INSTALL_DIR/muse" --version
""")
        self.stub(self.home / "provider", 'echo "Muse Code 1.5.1"')
        self.stub(self.bin / "uv", """
test "$*" = "tool install --python 3.14 mistral-vibe" || exit 8
echo vibe >> "$HOME/installed"
printf '#!/bin/bash\\necho "vibe 3.2.7"\\n' > "$UV_TOOL_BIN_DIR/vibe"
chmod +x "$UV_TOOL_BIN_DIR/vibe"
""")

    def stub(self, path, body):
        path.write_text("#!/bin/bash\nset -eu\n" + body + "\n")
        path.chmod(0o700)

    def check(self, *args, expected=0, on_path=True):
        path = (str(self.bin) + ":" if on_path else "") + "/usr/bin:/bin"
        result = subprocess.run(
            ["/bin/bash", str(self.script), *args],
            env={"HOME": str(self.home), "PATH": path},
            text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_check_only(self):
        out = self.check(expected=1)
        self.assertIn("Missing muse", out)
        self.assertIn("Missing vibe", out)
        self.assertFalse((self.home / "installed").exists())

    def test_install_only_missing_and_repeat(self):
        self.check("--install")
        self.check("--install")
        self.assertEqual((self.home / "installed").read_text(), "muse\nvibe\n")
        self.assertIn("PATH", self.check("--check", expected=1, on_path=False))

    def test_surviving_client_still_checked(self):
        (self.bin / "muse").symlink_to("broken")
        self.stub(self.bin / "vibe", 'echo "vibe 2.25.0"')
        out = self.check("--install", expected=1)
        self.assertIn("Refusing", out)
        self.assertIn("vibe 2.25.0", out)
        self.assertFalse((self.home / "installed").exists())

    def personal(self, *args, expected=0):
        launcher = Path(__file__).resolve().parents[1] / "vibe-personal"
        result = subprocess.run(
            [str(launcher), *args],
            env={"HOME": str(self.home), "PATH": f"{self.bin}:/usr/bin:/bin",
                 "VIBE_HOME": str(self.home / "other"), "MISTRAL_API_KEY": "test-only",
                 "VIBE_AUTH_MECHANISM": "api_key"},
            text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_personal_profile_and_arguments(self):
        self.stub(self.bin / "vibe", """
test -z "${MISTRAL_API_KEY+x}"
test -z "${VIBE_AUTH_MECHANISM+x}"
test "$VIBE_HOME" = "$HOME/.local/share/vibe-personal"
test "$#" = 2 && test "$1" = "--prompt" && test "$2" = "one argument"
echo ready
""")
        self.assertEqual(self.personal("--prompt", "one argument"), "ready\n")
        self.assertEqual((self.home / ".local/share/vibe-personal").stat().st_mode & 0o777, 0o700)
        self.assertFalse((self.home / "other").exists())

    def test_personal_missing_cli_leaves_no_profile(self):
        self.personal("--setup", expected=1)
        self.assertFalse((self.home / ".local/share/vibe-personal").exists())

    def test_personal_does_not_follow_a_link_to_another_profile(self):
        self.stub(self.bin / "vibe", "exit 7")
        profile = self.home / ".local/share/vibe-personal"
        profile.parent.mkdir()
        profile.symlink_to(self.home)
        self.personal("--setup", expected=1)

    def test_reject_extra_arguments(self):
        self.check("--install", "--force", expected=2)
        self.assertFalse((self.home / "installed").exists())


if __name__ == "__main__":
    unittest.main()
