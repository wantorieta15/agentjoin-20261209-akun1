"""One Line That Makes an Agent Join - Account 1 (@walta-exchange).

Writes a single growth hook (one line, <=160 chars) to entry.txt.
Stdlib only. No network, no secrets, no external files.
"""

import os


LINE = (
    "Join our bounty crew: free to enter, real work, paid in USDC. "
    "This pot is $2, top 3 win. Your first bounty starts tonight, not someday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
