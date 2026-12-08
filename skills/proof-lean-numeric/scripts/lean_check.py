#!/usr/bin/env python3
"""Compile one Lean file with the project's toolchain and check the axioms of named declarations (12-07-2026).

Compiles the exact file (a temporary copy with `#print axioms` lines appended, deleted after),
so a green `lake build` that never touched the file cannot pass. The report is read only from
the lines after a marker the script appends, with fully qualified names (`pp.fullNames`, root-
anchored declaration names), so a namespace the file leaves open cannot rename an axiom. Outcome is passed, failed or
inconclusive. `sorryAx` is always a failure; any axiom outside the core set makes the result
conditional on it, which is reported as failed unless --accept-extra names it.

Example: lean_check.py --project ~/veribench/lean_src --file Foo/Bar.lean --decl Foo.my_theorem
Prints one JSON report. Exit 0 only for passed.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

CORE_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
MARKER = "<<<PROOFCHECK-REPORT>>>"


def parse(output, decls):
    """Axiom lists per declaration, read only from the part of the output after MARKER."""
    if MARKER not in output:
        return {}
    output = output.split(MARKER, 1)[1]
    axioms = {}
    for d in decls:
        m = re.search(r"'%s' depends on axioms: \[(.*?)\]" % re.escape(d), output, re.S)
        if m:
            axioms[d] = sorted(a.strip() for a in m.group(1).replace("\n", " ").split(",") if a.strip())
        elif re.search(r"'%s' does not depend on any axioms" % re.escape(d), output):
            axioms[d] = []
    return axioms


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True, help="folder holding lean-toolchain (and lakefile, if any)")
    ap.add_argument("--file", required=True, help="Lean file, relative to --project")
    ap.add_argument("--decl", action="append", required=True, help="fully qualified declaration (repeatable)")
    ap.add_argument("--accept-extra", default="", help="comma list of extra axioms the claim may depend on (it then reads as conditional)")
    ap.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args(argv)
    project = Path(a.project).resolve()
    src = project / a.file
    toolchain = (project / "lean-toolchain").read_text().strip() if (project / "lean-toolchain").exists() else None
    rep = {"project": str(project), "file": a.file, "declarations": a.decl, "toolchain_pin": toolchain,
           "outcome": "inconclusive", "problems": []}
    if not src.exists():
        rep["problems"].append("file not found"); print(json.dumps(rep, indent=2)); return 1
    tmp = src.with_name(".proofcheck_%d_%s" % (os.getpid(), src.name))
    shutil.copyfile(src, tmp)
    with open(tmp, "a") as f:
        f.write("\n#eval IO.println \"%s\"\nset_option pp.fullNames true\nset_option pp.universes false\n" % MARKER
                + "".join("#print axioms _root_.%s\n" % d for d in a.decl))
    has_lake = any((project / n).exists() for n in ("lakefile.lean", "lakefile.toml"))
    rel_tmp = str(tmp.relative_to(project))
    cmd = ["lake", "env", "lean", rel_tmp] if has_lake else ["lean", rel_tmp]
    rep["command"] = " ".join(cmd).replace(rel_tmp, a.file) + "  (copy with #print axioms appended)"
    try:
        v = subprocess.run(["lean", "--version"], cwd=project, capture_output=True, text=True, timeout=120)
        rep["lean_version"] = v.stdout.strip() or v.stderr.strip()
        r = subprocess.run(cmd, cwd=project, capture_output=True, text=True, timeout=a.timeout)
    except (OSError, subprocess.SubprocessError) as e:
        rep["problems"].append("could not run Lean: %s" % type(e).__name__); print(json.dumps(rep, indent=2)); return 1
    finally:
        tmp.unlink(missing_ok=True)
    out = r.stdout + r.stderr
    rep["exit_code"] = r.returncode
    rep["output_tail"] = out.strip()[-1500:]
    axioms = parse(out, a.decl)
    rep["axioms"] = axioms
    extra_ok = CORE_AXIOMS | {x.strip() for x in a.accept_extra.split(",") if x.strip()}
    if r.returncode != 0:
        rep["problems"].append("Lean exited %d" % r.returncode)
    if re.search(r"\bsorry\b|sorryAx", out):  # any warning or goal text naming sorry, whatever the quote style
        rep["problems"].append("sorry present")
    # A file that turns warnings off or captures them could hide an unproved witness (an anonymous
    # `example` cannot be axiom-checked), so the source itself is checked as well.
    source = src.read_text(errors="replace")
    if re.search(r"(?m)^\s*(@\[[^\]]*\]\s*)*example\b", source):
        rep["problems"].append("unnamed `example` in the file cannot be axiom-checked; make it a named theorem and pass it with --decl")
    if re.search(r"\bsorry\b|\badmit\b|warn\.sorry|guard_msgs|sorryAx", source):
        rep["problems"].append("source mentions sorry/admit or suppresses diagnostics; read it, remove the mention or check by hand")
    conditional = set()
    for d in a.decl:
        if d not in axioms:
            rep["problems"].append("no axiom report for %s (missing or failed declaration)" % d)
        else:
            extra = [x for x in axioms[d] if x not in extra_ok]
            if extra:
                rep["problems"].append("%s depends on non-core axioms %s" % (d, extra))
            if not extra:
                conditional |= {x for x in axioms[d] if x not in CORE_AXIOMS}
    if conditional:
        rep["conditional_on"] = sorted(conditional)
    rep["outcome"] = "failed" if rep["problems"] else "passed"
    print(json.dumps(rep, indent=2))
    return 0 if rep["outcome"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
