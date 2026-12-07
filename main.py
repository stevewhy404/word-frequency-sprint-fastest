"""Word Frequency Sprint: fastest word counter.

Reads the single text file in /input and writes the 100 most frequent
words with their counts to /output/<same id>.out, one "word count" line
each, most frequent first, ties in alphabetical order.

A word is a maximal run of ASCII letters; counting is case-insensitive
and every other byte (digits, punctuation, whitespace, underscore,
apostrophe, hyphen, BOM, CRLF, any non-ASCII byte) is a separator.

Speed: everything runs on bytes in C. One bytes.translate pass maps
every non-letter byte to a space and folds A-Z to a-z at the same time
(bytes.lower would only touch ASCII A-Z anyway, so no non-ASCII byte
can become a letter), bytes.split tokenises, and collections.Counter
counts with its C accelerator. Sorting is two C-level sorts: by word first, then a stable
sort by count descending, which leaves equal counts in alphabetical
order. No regex, no casefold, no per-character loop, no list.count.
"""

import os
from collections import Counter
from operator import itemgetter

# 256-byte translation table: ASCII letters map to their lower-case form
# (A-Z fold to a-z, a-z stay), every other byte maps to a space (the
# separator). Folding case inside the table saves a second pass over the
# whole text: bytes.lower would only touch ASCII A-Z anyway, and no
# non-ASCII byte can become an ASCII letter under lower-casing.
_TABLE = bytes(
    (b + 32) if 65 <= b <= 90 else (b if 97 <= b <= 122 else 32)
    for b in range(256)
)


def main():
    names = os.listdir("/input")
    in_name = names[0]
    in_path = os.path.join("/input", in_name)
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    out_path = os.path.join("/output", stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    words = data.translate(_TABLE).split()
    counts = Counter(words)

    # Sort by word (C-level bytes comparison), then a stable sort by
    # count descending keeps equal counts alphabetical.
    items = sorted(counts.items())
    items.sort(key=itemgetter(1), reverse=True)
    top = items[:100]

    os.makedirs("/output", exist_ok=True)
    with open(out_path, "wb") as f:
        for word, count in top:
            f.write(word)
            f.write(b" ")
            f.write(str(count).encode("ascii"))
            f.write(b"\n")


if __name__ == "__main__":
    main()
