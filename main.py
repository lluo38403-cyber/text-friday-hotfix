"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun bounty entry."""

import os

ENTRY = """hotfix: stop checkout crashing on Friday 5pm; patched, deployed, tests green — weekend saved"""


def main():
    if not ENTRY.strip():
        raise SystemExit("empty entry")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print(ENTRY)
    print("done:", target, f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
