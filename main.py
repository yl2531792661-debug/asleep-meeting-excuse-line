"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Angles drafted:
1. I closed my eyes to visualise the roadmap; the roadmap was dark and very quiet.
2. Sorry — I wasn't asleep, I was stress-testing this meeting for boredom, and it passed with flying colours.
3. I was resting my eyes so my ears could work overtime.

Winner: Angle 2. It flips the accusation onto the meeting itself and the verdict 'passed with flying colours' is the punchline.
"""

import os
from pathlib import Path

# Final line; the boredom verdict flips the blame onto the meeting.
ENTRY = "Sorry — I wasn't asleep, I was stress-testing this meeting for boredom, and it passed with flying colours."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1 to 160 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
