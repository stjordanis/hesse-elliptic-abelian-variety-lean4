#!/usr/bin/env python3
"""Fail unless every `#print axioms` report is a subset of the three standard Lean axioms.

Usage:  lake env lean AxiomAudit.lean > axioms.txt ; python3 scripts/check_axioms.py axioms.txt

Standard library only. Exit code 0 = PASS, 1 = FAIL.
"""
import re
import sys
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
EXPECTED_REPORTS = 29  # number of `#print axioms` lines in AxiomAudit.lean


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_axioms.py <lean-output-file>")
        return 1
    text = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
    # Lean wraps long lists over several lines; join the bracketed list before parsing.
    reports = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", text, re.S)
    no_axiom = re.findall(r"'([^']+)' does not depend on any axioms", text)
    bad = []
    for decl, axioms in reports:
        used = {a.strip() for a in axioms.replace("\n", " ").split(",") if a.strip()}
        extra = used - ALLOWED
        if extra:
            bad.append((decl, sorted(extra)))
    total = len(reports) + len(no_axiom)
    print(f"axiom reports parsed: {total} (expected {EXPECTED_REPORTS})")
    for decl, extra in bad:
        print(f"FORBIDDEN AXIOMS in {decl}: {extra}")
    if re.search(r"\berror\b", text):
        print("Lean reported an error while running AxiomAudit.lean")
        return 1
    if bad or total != EXPECTED_REPORTS:
        print("AXIOM AUDIT: FAIL")
        return 1
    print("AXIOM AUDIT: PASS (all declarations use only propext, Classical.choice, Quot.sound)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
