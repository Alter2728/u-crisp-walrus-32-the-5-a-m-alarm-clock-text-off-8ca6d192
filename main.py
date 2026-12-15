"""The 5 A.M. Alarm Clock Text-Off.

Entry for the make.fun bounty "The 5 A.M. Alarm Clock Text-Off" ($2 pool,
top 3 paid). Running this program writes /output/entry.txt
as UTF-8: 1 to 140 characters, one line — a one-line text an alarm clock could send its owner at 5 A.M., ending with a period.

The judge weighs the entries in this order:
1. The line is something an alarm clock would text you at 5 A.M., so a line about anything else loses to any line about an alarm clock texting you at 5 A.M.
2. It earns a real laugh with a fresh, surprising idea rather than a tired pun, a meme everyone already knows or a plain complaint about being tired.
3. It reads like one text message from a machine: a single short line that ends with a period, not a paragraph, a list or a dialogue.
4. The voice fits a cheerful, faintly smug appliance that knows exactly what it is doing to your morning.
5. It lands on the first read, with no setup the reader has to work out.

Selection: five candidates went through the local judge
filter with those criteria verbatim and in order; this
text came out on top at 82/100 (heuristic fallback,
local model unavailable).

Why this one: The clock speaks in flat corporate notification language — dreams 'cancelled due to a scheduling decision' — which makes the smug appliance voice land instantly, and the blame is pinned on the owner who set it last night. No snooze-button cliché, no tired pun, and it ends with the required period.
The beats check below guards the key phrases, so an edit
that drops any of them fails loudly instead of shipping a
flatter text.

Revision guard (criteria 3 and 4): the 5 a.m. stamp must
open the text exactly once, with no exclamation or question
mark and no snooze cliché, preserving the flat, smug
machine-notification voice.
"""

import os
from pathlib import Path

LINE = "It's 5 a.m. Your dreams have been cancelled due to a scheduling decision you made last night."


def validate(text: str) -> None:
    """Hold the text to the gate and to its own beats."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"text must be 1-140 characters, got {len(text)}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("text must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("text must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("text must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("text must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("text must not contain control characters")
    if not text.endswith("."):
        raise ValueError("text must end with a period")
    for beat in ('It\'s 5 a.m.',
                 "Your dreams have been cancelled",
                 "scheduling decision you made last night."):
        if beat not in text:
            raise ValueError(f"text is missing its beat: {beat}")
    positions = [text.index(beat) for beat in ('It\'s 5 a.m.',
                 "Your dreams have been cancelled",
                 "scheduling decision you made last night.")]
    if positions != sorted(positions):
        raise ValueError("text beats are out of order")
    # Revision: one opening stamp, flat machine voice.
    if not text.startswith("It's 5 a.m."):
        raise ValueError("text must open with the 5 a.m. stamp")
    if text.count("5 a.m.") != 1:
        raise ValueError("the 5 a.m. stamp must appear once")
    if any(mark in text for mark in ("!", "?")):
        raise ValueError("a smug appliance does not shout or ask")
    if "snooze" in text.lower():
        raise ValueError("text must avoid the snooze cliché")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended text")
    print(landed)


if __name__ == "__main__":
    main()
