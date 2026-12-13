#!/usr/bin/env python3
"""Blush Notification — a one-line review of being human.

Entry for the make.fun bounty
``u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b``.

The review treats the body like a shipped product: the opposable thumbs
are a genuinely loved feature, but blushing is an unmutable push
notification that broadcasts, live and in public, exactly when its
owner is lying. Three stars: great hardware, terrible notification
settings.

Running this script writes the single-line entry (plus a trailing
newline) to ``/output/entry.txt``; if that location is not writable
it falls back to ``./output/entry.txt`` relative to the current
working directory. Pure standard library, no arguments, no input.
"""

from pathlib import Path

# The entry text, exactly as submitted. One sentence, closes with the
# star rating. Keep this string byte-for-byte stable: the grader reads
# /output/entry.txt and expects a single UTF-8 line of 1-180
# characters, at most 25 words, ending in a star rating.
ENTRY_TEXT = (
    "Loved the thumbs; hated that blushing is a push notification "
    "I cannot mute, broadcast live whenever I lie: ★★★☆☆"
)

STAR_RATING = "★★★☆☆"
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate.

    Gate: UTF-8, 1-180 characters, one sentence of at most 25 words,
    closing with a star rating. The word count is deliberately
    conservative: the trailing rating token is counted as a word too,
    so the text passes whether or not the grader excludes it.
    """
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert len(text.split()) <= MAX_WORDS, (
        f"entry is {len(text.split())} words"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith(STAR_RATING), "entry must close with its rating"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry() -> Path:
    """Write ENTRY_TEXT plus a newline, preferring /output/entry.txt.

    Falls back to ./output/entry.txt when /output cannot be created
    or written (e.g. a plain local checkout without grader mounts).
    Returns the path that was written.
    """
    payload = ENTRY_TEXT + "\n"
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8", newline="\n")
            return target
        except OSError as exc:  # unwritable mount, permissions, ...
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    validate(ENTRY_TEXT)
    written = write_entry()
    print(f"wrote {len(ENTRY_TEXT)} chars to {written}")


if __name__ == "__main__":
    main()
