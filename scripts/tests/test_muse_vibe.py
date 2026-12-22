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

    def test_reject_extra_arguments(self):
        self.check("--install", "--force", expected=2)
        self.assertFalse((self.home / "installed").exists())


if __name__ == "__main__":
    unittest.main()
