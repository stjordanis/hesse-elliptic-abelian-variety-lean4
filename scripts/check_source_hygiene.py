#!/usr/bin/env python3
"""Static hygiene gate for every Lean source file in the repository.

Rejects (outside comments and string literals): `sorry`, `admit`, `native_decide`,
`axiom` declarations, `@[implemented_by]`, `@[extern]`, `unsafe`, `Lean.ofReduceBool`,
`Lean.trustCompiler`, `debug.skipKernelTC`, and `set_option maxHeartbeats 0`.
Standard library only. Exit code 0 = PASS, 1 = FAIL.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN = [
    (re.compile(r"\bsorry\b"), "sorry"),
    (re.compile(r"\badmit\b"), "admit"),
    (re.compile(r"\bnative_decide\b"), "native_decide"),
    (re.compile(r"(^|\s)axiom\s"), "axiom declaration"),
    (re.compile(r"implemented_by"), "implemented_by"),
    (re.compile(r"@\[\s*extern"), "extern"),
    (re.compile(r"\bunsafe\b"), "unsafe"),
    (re.compile(r"ofReduceBool"), "Lean.ofReduceBool"),
    (re.compile(r"trustCompiler"), "Lean.trustCompiler"),
    (re.compile(r"skipKernelTC"), "debug.skipKernelTC"),
    (re.compile(r"maxHeartbeats\s+0\b"), "maxHeartbeats 0"),
]


def strip_comments_and_strings(src: str) -> str:
    out = []
    i, n, depth = 0, len(src), 0
    while i < n:
        if depth == 0 and src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if src.startswith("/-", i):
            depth += 1
            i += 2
            continue
        if depth > 0 and src.startswith("-/", i):
            depth -= 1
            i += 2
            continue
        if depth > 0:
            out.append("\n" if src[i] == "\n" else " ")
            i += 1
            continue
        if src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            out.append('""')
            i = j + 1
            continue
        out.append(src[i])
        i += 1
    return "".join(out)


def main() -> int:
    files = sorted(p for p in ROOT.rglob("*.lean") if ".lake" not in p.parts)
    failures = 0
    for p in files:
        code = strip_comments_and_strings(p.read_text(encoding="utf-8"))
        for lineno, line in enumerate(code.splitlines(), 1):
            for rx, label in FORBIDDEN:
                if rx.search(line):
                    print(f"{p.relative_to(ROOT).as_posix()}:{lineno}: forbidden token: {label}")
                    failures += 1
    print(f"scanned {len(files)} Lean files")
    if failures:
        print(f"SOURCE HYGIENE: FAIL ({failures} findings)")
        return 1
    print("SOURCE HYGIENE: PASS (0 sorry, 0 admit, 0 native_decide, 0 axiom, 0 unsafe/extern/implemented_by)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
