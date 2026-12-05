"""The Apology After the Wrong Fix: write the apology line to /output/entry.txt."""

import os

TEXT = "I was absolutely certain I'd fixed it, which is how the real bug got a promotion and a changelog entry."

OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # The grader collects outputs as another user, so leave it readable.
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
