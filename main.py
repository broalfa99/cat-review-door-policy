"""One Line Only: Your Cat's Honest Review of You — make.fun bounty entry.

One line written as the honest review a cat would give its human: the
eternal closed-door grievance, judged in one sentence, with the cat filing
its complaint with management — repeatedly. No can opener, no empty bowl,
no star rating. The program writes the single review to /output/entry.txt.
"""

import os

REVIEW = "The door policy is a disgrace: closed when I want in, open when I want out, and management has been notified repeatedly."


def main() -> None:
    assert 1 <= len(REVIEW) <= 120, f"review is {len(REVIEW)} chars, must be 1-120"
    assert REVIEW == REVIEW.strip(), "review must not start or end with whitespace"
    assert "\n" not in REVIEW, "review must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Read back and prove the file holds exactly the review, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == REVIEW, "entry.txt does not match the review"
    print(f"wrote {len(written)}-char cat review to /output/entry.txt")


if __name__ == "__main__":
    main()
