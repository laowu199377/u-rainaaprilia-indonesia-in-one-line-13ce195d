"""Indonesia in One Line — one vivid line promoting Indonesia.

Writes a single line to /output/entry.txt (via MAKEFUN_OUTPUT_DIR or
the local "output" directory): one concrete scene, Borobudur at dawn,
that makes a reader who has never been to Indonesia want to book a
flight. Gate: /output/entry.txt must be 1-280 UTF-8 characters.
"""

import os

# Final line (196 chars, within the 280-char gate): sharper second half —
# "that is the morning Indonesia gives you" keeps the scene in the
# present tense, and "worth every hour of the flight" carries the
# book-now pull without sounding like a travel advert.
LINE = (
    "Stand on Borobudur at 4 a.m. as mist lifts off a "
    "thousand-year-old temple and the jungle below wakes up singing "
    "\u2014 that is the morning Indonesia gives you, and it is worth "
    "every hour of the flight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
