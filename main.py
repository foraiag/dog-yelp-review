"""Dog Yelp review entry: emit exactly one review line."""

import os

REVIEW = (
    "★★★★☆ Great human: feeds me, walks me, throws the ball. "
    "Docked one star for pretending the vacuum isn't a monster "
    "and for 'five more minutes' meaning an hour."
)
MAX_CHARS = 199


def destination():
    """Prefer the grader's /output, fall back to a local folder."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(REVIEW) <= MAX_CHARS, len(REVIEW)
    assert "\n" not in REVIEW
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    # Read back so a silent short write cannot pass unnoticed.
    with open(target, encoding="utf-8") as handle:
        assert handle.read().strip() == REVIEW
    print(REVIEW)


if __name__ == "__main__":
    main()
