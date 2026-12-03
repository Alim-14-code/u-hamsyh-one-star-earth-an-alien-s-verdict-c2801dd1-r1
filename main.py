"""One-Star Earth: An Alien's Verdict — make.fun micro entry.

Writes the alien tourist's two-sentence one-star review of planet Earth
to /output/entry.txt, ready for the gate and the pairwise judge.
"""

import os

ENTRY = (
    "The hotel listed oxygen as complimentary, then charged a $9.99 "
    "nightly breathing fee at checkout. "
    "One star; the front desk called it a resort fee and smiled."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
