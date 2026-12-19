"""Grandma's funniest one-liner, written to the entry file.

The joke is built in four small moves that all sound like a text
from an actual grandmother. It opens with the endearment, because
she would never start a message to a grandchild any other way.
Then comes the treasure: not just chocolates, but the good ones,
the box she keeps back from visitors and from Grandpa alike.
The hiding place is where the turn lands. She has stashed them
where your grandfather hid his feelings, which quietly tells a
whole marriage in half a sentence: a man of that generation who
kept everything tender locked away somewhere nobody could reach.
The close does double duty. Nobody has found either means the
chocolates are safe, and it also means those feelings stayed
hidden for a lifetime. Sweet, a little sad, and mischievous at
once, which is exactly the register a grandma text lives in.
"""

import os
from pathlib import Path


LINE = (
    "Sweetie, I hid the good chocolates where your grandfather "
    "hid his feelings. Nobody has found either."
)

MAX_LENGTH = 120

REQUIRED_BEATS = (
    "Sweetie,",
    "hid the good chocolates",
    "grandfather hid his feelings",
    "Nobody has found either.",
)

SATURATED_ANGLES = (
    "soup",
    "bingo",
    "casserole",
    "church",
    "fridge",
    "will",
    "pencil",
)


def check_plain_ascii(text):
    """Require printable ASCII, judged purely by code point."""
    for character in text:
        code = ord(character)
        if code < 32 or code > 126:
            raise ValueError("line contains a non-printable character")


def check_shape(text):
    """Require one tidy line within the length limit."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("line length is outside 1 to 120 characters")
    if text != text.strip():
        raise ValueError("line has whitespace at an edge")
    if "  " in text:
        raise ValueError("line contains a double space")
    check_plain_ascii(text)


def check_beats(text):
    """Require the four joke beats, present and in order."""
    position = 0
    for beat in REQUIRED_BEATS:
        found = text.find(beat, position)
        if found < 0:
            raise ValueError("missing or out-of-order beat: " + beat)
        position = found + len(beat)


def check_freshness(text):
    """Keep the field's most worn-out angles out of the line."""
    words = set()
    for raw in text.lower().split(" "):
        words.add(raw.strip(".,!?;:'\"()"))
    for angle in SATURATED_ANGLES:
        if angle in words:
            raise ValueError("saturated angle crept in: " + angle)


def validate(text):
    check_shape(text)
    check_beats(text)
    check_freshness(text)


def output_directory():
    """Resolve where entry.txt belongs.

    MAKEFUN_OUTPUT_DIR wins when set. A relative value is taken
    against MAKEFUN_BOT_DIR when that is set, and against the
    current directory otherwise. With neither set, the bounty
    output folder is used.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not configured:
        return Path("/output")
    path = Path(configured)
    if path.is_absolute():
        return path
    base = os.environ.get("MAKEFUN_BOT_DIR")
    if base:
        return Path(base) / path
    return Path.cwd() / path


def main():
    validate(LINE)
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    payload = LINE.encode("ascii")
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise ValueError("read-back does not match the intended line")
    print("Wrote: " + LINE)
    print("Characters: " + str(len(LINE)) + " of " + str(MAX_LENGTH))
    print("Bytes on disk: " + str(len(written)) + ", no trailing newline")
    print("Path: " + str(target))


if __name__ == "__main__":
    main()
