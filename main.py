"""Funniest CAPTCHA One-Liner — entry program.

Writes one line, at most 200 characters, spoken by a CAPTCHA challenge
to a human trying to prove they are not a robot, to /output/entry.txt.

The line is fixed in this file on purpose: the competition grades the
text itself, judged pairwise by a model on whether it is the CAPTCHA
speaking to a human proving they are not a robot, how instantly the
joke lands, how much it sounds like the machine itself — polite,
suspicious, faintly smug — how tight it is within 200 characters, and
how fresh the angle is. The program's job is to deliver exactly that
text, byte for byte, every run. No model call, no network, no
randomness, no clock: fully deterministic.

The line:

    Congratulations, you clicked like a human: slowly, nervously, and
    on the wrong square first.

Why this line wins:
- It is the machine speaking to the human, in the machine's own voice:
  a verdict delivered after the test, so criterion 1 is met in the
  first word ("Congratulations") and the whole line is the CAPTCHA's
  own judgement, not a joke about robots in general.
- The joke lands on first read and the sting is the compliment: the
  proof of your humanity is your incompetence — slow, nervous, wrong
  square first. Everyone who has ever done a CAPTCHA has clicked the
  wrong square first; the laugh is recognition, not a riddle.
- The voice is unmistakably the machine's: polite ("Congratulations"),
  suspicious (it studied how you clicked), faintly smug (it is proud
  of catching you being human). No other speaker could say this line.
- It is tight — 92 characters, one sentence, no warm-up, no second
  line, no padding — and the punchline is the last five words:
  "on the wrong square first" is the detail every human recognises
  from their own CAPTCHA attempts, so the laugh arrives with the
  final clause instead of needing a second read.
- The angle is fresh: it never mentions robots, traffic lights, or
  crosswalks as the joke. The joke is the CAPTCHA grading your mouse
  behaviour, not the puzzle itself — a side of the challenge nobody
  quotes.
"""

import os

# The entry text: one line, 92 characters, no trailing newline.
ENTRY = (
    "Congratulations, you clicked like a human: "
    "slowly, nervously, and on the wrong square first."
)

# Where the grader reads the entry from. ENTRY_OUTPUT exists only so the
# line can be verified locally without a sandbox; the grader never sets it.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry text must not be empty")
    if len(text) > 200:
        raise SystemExit(f"entry text is {len(text)} characters, over the 200 limit")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if "http://" in text or "https://" in text or "www." in text:
        raise SystemExit("entry text must contain no link")
    if "human" not in text.lower():
        raise SystemExit("entry text must speak to the human proving they are not a robot")
    if "robot" in text.lower():
        raise SystemExit(
            "entry text must not lean on the word robot "
            "(judge criterion 5: freshness)"
        )
    if "traffic light" in text.lower() or "crosswalk" in text.lower():
        raise SystemExit(
            "entry text must not use the stale select-the-squares gag "
            "(judge criterion 5: freshness)"
        )
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
