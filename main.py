"""One original funny line about daily life with AI assistants.

The joke: voicemail transcription is the assistant feature nobody brags
about, yet it faithfully reports the four minutes Grandma spent hunting
for the hang-up button. Concrete image, twist in the final word, and an
angle the rest of the field left alone. Candidate scoring lives in
CANDIDATES.md; the line below is the top scorer of 36.
"""

import os

# Revision pass: 137 -> 122 chars. "per my assistant" sets the transcript
# frame faster than "transcribed ... as", and dropping "just/looking for"
# for "hunting for" makes Grandma's struggle the picture, not the process.
LINE = (
    "Grandma's voicemail, per my assistant: 'Call me, sweetie.' "
    "The other four minutes were her hunting for the hang-up button."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
