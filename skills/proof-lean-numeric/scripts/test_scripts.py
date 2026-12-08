#!/usr/bin/env python3
"""Fixtures for lean_check.py and numeric_check.py. Needs `lean` on PATH for the Lean cases
(skipped otherwise). Run: python3 test_scripts.py"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import lean_check  # noqa: E402
import numeric_check  # noqa: E402

CASES = {
    "good": ("theorem good (a b : Nat) : a + b = b + a := Nat.add_comm a b\n", "good", "passed"),
    "sorry": ("theorem bad (a b : Nat) : a + b = b + a := by sorry\n", "bad", "failed"),
    "extra_axiom": ("axiom magic : False\ntheorem bad2 : 1 = 2 := magic.elim\n", "bad2", "failed"),
    "type_error": ("theorem bad3 (a : Nat) : a = a + 1 := rfl\n", "bad3", "failed"),
    "missing_decl": ("theorem other (a : Nat) : a = a := rfl\n", "not_there", "failed"),
    "anonymous_sorry_witness": ("theorem t (h : False) : (1 : Nat) = 2 := h.elim\nexample : False := by sorry\n", "t", "failed"),
    "universe_polymorphic_classical": ("set_option pp.universes true\ntheorem u {α : Type _} (p : Prop) : p ∨ ¬p := Classical.em p\n", "u", "passed"),
    "suppressed_sorry_witness": ("set_option warn.sorry false\ntheorem t2 (h : False) : (1 : Nat) = 2 := h.elim\nexample : False := by sorry\n", "t2", "failed"),
    "unnamed_example": ("theorem t3 (h : False) : (1 : Nat) = 2 := h.elim\nexample : True := trivial\n", "t3", "failed"),
    "classical_ok": ("theorem em' (p : Prop) : p ∨ ¬p := Classical.em p\n", "em'", "passed"),
}


@unittest.skipUnless(shutil.which("lean"), "lean not installed")
class LeanFixtures(unittest.TestCase):
    def run_case(self, name):
        src, decl, _ = CASES[name]
        proj = Path(tempfile.mkdtemp())
        (proj / "F.lean").write_text(src)
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = lean_check.main(["--project", str(proj), "--file", "F.lean", "--decl", decl])
        return rc, json.loads(buf.getvalue())

    def test_fixtures(self):
        for name, (_, _, want) in CASES.items():
            with self.subTest(name):
                rc, rep = self.run_case(name)
                self.assertEqual(rep["outcome"], want, rep)
                self.assertEqual(rc, 0 if want == "passed" else 1)

    def test_extra_axiom_reads_as_conditional_when_accepted(self):
        proj = Path(tempfile.mkdtemp())
        (proj / "F.lean").write_text(CASES["extra_axiom"][0])
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            lean_check.main(["--project", str(proj), "--file", "F.lean", "--decl", "bad2", "--accept-extra", "magic"])
        rep = json.loads(buf.getvalue())
        self.assertEqual(rep["conditional_on"], ["magic"])


    def lean_report(self, src, decls, extra=(), sub=None):
        import io, contextlib
        proj = Path(tempfile.mkdtemp())
        target = proj / (sub or "F.lean")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(src)
        args = ["--project", str(proj), "--file", sub or "F.lean"]
        for d in decls:
            args += ["--decl", d]
        if extra:
            args += ["--accept-extra", ",".join(extra)]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            lean_check.main(args)
        return json.loads(buf.getvalue())

    def test_open_namespace_cannot_rename_an_axiom(self):
        rep = self.lean_report("namespace H\naxiom propext : False\ntheorem t : 0 = 1 := propext.elim\n", ["H.t"])
        self.assertEqual(rep["outcome"], "failed", rep)

    def test_conditions_of_all_declarations_are_kept(self):
        src = ("opaque P : Prop\nopaque Q : Prop\naxiom hp : P\naxiom hq : Q\n"
               "theorem first : P := hp\ntheorem second : Q := hq\n")
        rep = self.lean_report(src, ["first", "second"], extra=["hp", "hq"])
        self.assertEqual((rep["outcome"], rep["conditional_on"]), ("passed", ["hp", "hq"]), rep)

    def test_nested_file_path(self):
        rep = self.lean_report("theorem n (a : Nat) : a = a := rfl\n", ["n"], sub="Foo/Bar.lean")
        self.assertEqual(rep["outcome"], "passed", rep)

    def test_named_witness_is_axiom_checked(self):
        good = "theorem t (n : Nat) (h : 0 < n) : n \u2260 0 := Nat.pos_iff_ne_zero.mp h\ntheorem w : \u2203 n : Nat, 0 < n := \u27e81, by decide\u27e9\n"
        self.assertEqual(self.lean_report(good, ["t", "w"])["outcome"], "passed")
        bad = good.replace("by decide", "by sorry")
        self.assertEqual(self.lean_report(bad, ["t", "w"])["outcome"], "failed")


class Numeric(unittest.TestCase):
    def test_selftest(self):
        numeric_check._selftest()

    def test_invalid_arithmetic_is_not_a_pass(self):
        nan = float("nan")
        with self.assertRaises(ValueError):
            numeric_check.check(lambda x: (0.0, 1.0), lambda r: 0, n=1, seed=0, abs_tol=nan)
        rep = numeric_check.check(lambda x: (10 ** 400, 0), lambda r: 0, n=1, seed=0, abs_tol=0.0)
        self.assertEqual((rep["outcome"], rep["invalid"]), ("inconclusive", 1))  # too large to report
        rep = numeric_check.check(lambda x: (1e308, -1e308), lambda r: 0, n=1, seed=0, abs_tol=0.0, rel_tol=1.9)
        self.assertEqual((rep["outcome"], rep["failed"]), ("failed", 1))  # exact: 2e308 apart, tolerance 1.9e308

    def test_int_float_difference_is_not_rounded_away(self):
        rep = numeric_check.check(lambda x: (9007199254740993, 9007199254740992.0), lambda r: 0, n=1, seed=0,
                                  abs_tol=0.0, rel_tol=0.0)
        self.assertEqual((rep["outcome"], rep["failed"]), ("failed", 1))


if __name__ == "__main__":
    unittest.main()
