#!/usr/bin/env python3
"""Numerical evidence for an identity or inequality, with invalid-result rules (12-07-2026).

A check is passed/failed/inconclusive, never "proved". NaN, infinity, an exception or zero
executed cases are invalid, not passes. Use from Python:

    from numeric_check import check
    rep = check(lambda x: (x * x, abs(x) ** 2), sampler=lambda rng: rng.uniform(-10, 10),
                n=10_000, seed=0, abs_tol=1e-9, rel_tol=1e-9, relation="eq")

Relations: "eq" (lhs == rhs within tolerance), "le" (lhs <= rhs + tolerance). Run this file
for the self-test: python3 numeric_check.py
"""
import json
import math
from fractions import Fraction
import random
import sys


def check(claim, sampler, n, seed, abs_tol, rel_tol=0.0, relation="eq", max_counterexamples=3):
    """claim(x) -> (lhs, rhs). Returns a report dict; outcome is passed, failed or inconclusive."""
    if relation not in ("eq", "le"):
        raise ValueError("relation must be eq or le")
    for name, tol in (("abs_tol", abs_tol), ("rel_tol", rel_tol)):
        if not isinstance(tol, (int, float)) or isinstance(tol, bool) or not math.isfinite(tol) or tol < 0:
            raise ValueError("%s must be a finite number >= 0" % name)
    rng = random.Random(seed)
    rep = {"relation": relation, "seed": seed, "abs_tol": abs_tol, "rel_tol": rel_tol, "requested": n,
           "executed": 0, "failed": 0, "invalid": 0, "skipped": 0, "worst_excess": None,
           "counterexamples": [], "invalid_examples": []}
    for _ in range(n):
        try:
            x = sampler(rng)
        except Exception as e:  # a sampler failure is a skipped case, reported
            rep["skipped"] += 1
            continue
        try:
            lhs, rhs = claim(x)
            ok_numbers = all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in (lhs, rhs))
            if ok_numbers:  # the comparison itself must stay finite (no overflow into NaN or infinity)
                # exact arithmetic: a large int next to a float must not lose its difference to rounding
                a, b = Fraction(lhs), Fraction(rhs)
                tol = Fraction(abs_tol) + Fraction(rel_tol) * max(abs(a), abs(b))
                exact = abs(a - b) - tol if relation == "eq" else a - b - tol
                excess = float(exact)  # OverflowError (a number too large to report) makes the case invalid
        except Exception as e:
            lhs = rhs = None
            ok_numbers = False
        if not ok_numbers:
            rep["invalid"] += 1
            if len(rep["invalid_examples"]) < max_counterexamples:
                rep["invalid_examples"].append(repr(x))
            continue
        rep["executed"] += 1
        if rep["worst_excess"] is None or excess > rep["worst_excess"]:
            rep["worst_excess"] = excess
        if exact > 0:
            rep["failed"] += 1
            if len(rep["counterexamples"]) < max_counterexamples:
                rep["counterexamples"].append({"input": repr(x), "lhs": lhs, "rhs": rhs})
    if rep["failed"]:
        rep["outcome"] = "failed"
    elif rep["executed"] == 0 or rep["invalid"] or rep["skipped"]:
        rep["outcome"] = "inconclusive"
    else:
        rep["outcome"] = "passed"
    return rep


def _selftest():
    sq = lambda rng: rng.uniform(-10, 10)
    assert check(lambda x: (x * x, abs(x) ** 2), sq, 1000, 0, 1e-9, 1e-12)["outcome"] == "passed"
    assert check(lambda x: (x, x + 1e-3), sq, 100, 0, 1e-9)["outcome"] == "failed"          # counterexample
    assert check(lambda x: (float("nan"), 0.0), sq, 100, 0, 1e-9)["outcome"] == "inconclusive"  # NaN is not a pass
    assert check(lambda x: (1 / 0, 0.0), sq, 100, 0, 1e-9)["outcome"] == "inconclusive"     # exception
    assert check(lambda x: (x, x), sq, 0, 0, 1e-9)["outcome"] == "inconclusive"             # zero cases
    assert check(lambda x: (x, x), lambda r: 1 / 0, 10, 0, 1e-9)["outcome"] == "inconclusive"  # sampler failure
    big = check(lambda x: (9007199254740993, 9007199254740992.0), lambda r: 0, 1, 0, 0.0, 0.0)
    assert big["outcome"] == "failed" and big["failed"] == 1                                 # int/float difference of 1 is kept
    assert check(lambda x: (10**400, 0), sq, 3, 0, 1e-9)["outcome"] == "inconclusive"        # too large to report
    assert check(lambda x: (x, x + 1), sq, 50, 0, 0.0, relation="le")["outcome"] == "passed"
    assert check(lambda x: (x + 1, x), sq, 50, 0, 0.0, relation="le")["outcome"] == "failed"
    assert check(lambda x: (1e308, -1e308), sq, 5, 0, 0.0, rel_tol=1.9)["outcome"] == "failed"  # exact: 2e308 apart, 1e307 over the tolerance
    for bad in (float("nan"), float("inf"), -1.0):
        try:
            check(lambda x: (x, x), sq, 1, 0, bad)
        except ValueError:
            pass
        else:
            raise AssertionError("tolerance %r accepted" % bad)
    print(json.dumps({"selftest": "passed"}))


if __name__ == "__main__":
    _selftest()
    sys.exit(0)
