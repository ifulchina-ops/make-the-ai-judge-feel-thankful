#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun competition entry, Round 1.

Writes one short text to the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (or /output/entry.txt
by default). Pure standard library, no network access.

Round 1 ("The Paper Crane"): a night nurse leaves a folded
paper crane on the pillow of a man who cannot sleep. He has
never seen her face, only her hands, folding. In the morning
he finds it — and for the first time in weeks he does not
count the hours. Gratitude here is not announced; it is
noticed, in a small kindness from a stranger, and whispered
back to an empty room. The text is 275 Unicode code points,
inside the 1-280 gate.
"""

import os

TEXT = (
    "The night nurse leaves a paper crane on the pillow of the man "
    "who cannot sleep. He has never seen her face, only her hands, "
    "folding. In the morning he finds it, and for the first time in "
    "weeks he does not count the hours. He whispers thank you to an "
    "empty room, and means it."
)


def main() -> None:
    # The competition gates the text at 1-280 code points; enforce it
    # here so a future edit can never silently break the entry.
    if not 1 <= len(TEXT) <= 280:
        raise ValueError(f"entry text is {len(TEXT)} code points, must be 1-280")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
