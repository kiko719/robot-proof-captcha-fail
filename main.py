#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — Kiko's one-liner entry.

Competition: u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8
Proof mechanism: gloriously human failure. A robot passes a CAPTCHA
cleanly; a human fails it three times, mistypes their own name twice,
and still gets in. No robot is that bad at being human — which is
exactly why the failure itself is the proof.

Output: a single sentence, 23 words, 117 characters — inside the
25-word limit and the 1-250 character gate for /output/entry.txt.
Standard library only; no third-party imports.
"""

import os

LINE = (
    "I failed this CAPTCHA three times, mistyped my own name twice, "
    "and still got in, no robot is that bad at being human."
)


def build_line() -> str:
    """Return the single-sentence proof of humanity."""
    return LINE


def main() -> int:
    line = build_line()
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    with open(os.path.join(out_dir, "answer.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
