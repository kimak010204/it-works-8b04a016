"""It Works on My Machine: One Line Excuse (make.fun).

This program holds the entry line for the bounty
"u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016": a single
English line, at most 200 characters, that comes right after
"it works on my machine". The line was picked by duelling candidate
lines against the strongest live entries with the mock-judge harness
(GLM-5.3 Flash, the same model as the real judge) and keeping the
clear two-way winner.

Running it validates the line (one line, 1-200 characters) and writes
it to $MAKEFUN_OUTPUT_DIR/entry.txt, then prints it.
"""

import os

MAX_CHARS = 200

LINE = "because the payment webhook points at my laptop's localhost, and at 9:58 a.m. Priya from QA ran checkout on staging while finance watched 214 paid orders vanish into a port nobody listens on."


def validate(line: str) -> None:
    """Raise ValueError unless the line is a single line of 1-200 chars."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what was written must be exactly the entry line.
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("written entry does not match LINE")
    print(LINE)


if __name__ == "__main__":
    main()
