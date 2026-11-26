"""Name the Robot Band — make.fun one-line entry.

Decision record (candidates weighed on humour first, freshness second):

1. "The Beeples — hit single 'All You Need Is Love.exe' crashed on the
   first chorus."
   The Beatles parody is instant and the .exe gag is on-brand for robots,
   but the second half is a generic crash joke that any robot entry could
   use; it does not grow out of the band name itself.

2. "Ctrl+Alt+Delete — hit single 'Blue Screen of Love' crashed every
   first dance it played."
   A real command as a band name is a solid premise and "first dance"
   gives the song a scene, but "Blue Screen of Love" is pun-shaped noise:
   two familiar phrases stapled together with no surprise in the middle.

3. CHOSEN: "The Roomba Stones — hit single 'Suck It Up' swept the charts
   and the living room."
   Wins because the joke works twice from one premise: a vacuum-cleaner
   robot band named after the Rolling Stones, whose hit is literally
   about sucking things up. "Swept the charts" is a chart joke and a
   cleaning joke at once, and "and the living room" is the second laugh
   that fits the name instead of explaining it. It reads like a band you
   could repeat to a friend, and it says it in one breath.

   Freshness note: robot-band entries usually lean on "beep boop" or a
   crash gag; this one avoids both and builds the whole joke out of a
   household appliance's actual job, which is a less-travelled angle.
   The em dash is part of the line's rhythm, not decoration.

The program writes exactly this line (plus a trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python stdlib only.
"""

import os

ENTRY = "The Roomba Stones \u2014 hit single 'Suck It Up' swept the charts and the living room."


def validate_line(line: str) -> None:
    """Gate check: the entry must be 1-200 chars, a single line, and
    not only whitespace — matching the competition's sealed scorer."""
    assert isinstance(line, str) and line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"


def main() -> None:
    validate_line(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
