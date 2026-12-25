"""Beat the Alarm: last words of a phone at 1 percent.

Gate: /output/entry.txt, UTF-8, 1-159 characters, one line.
Judge order: funny final line from a phone at 1 percent, the
laugh, the dying phone's dramatic voice, sharp wording with
the punch at the end, clean everyday readability. Drafts are
scored in that order; crowded angles (tell my charger I loved
her, delete my screenshots, lower the brightness) are avoided
for the alarm the phone has served every morning.
"""

import os

# (line, on_subject, laugh, voice, sharp, readable)
DRAFTS = [
    (
        "One percent left: tell my 6 a.m. alarm I finally beat "
        "it, and that the snooze button sends its regards from "
        "the other side.",
        5, 5, 5, 5, 5,
    ),
    (
        "If I die, delete the 4,000 screenshots of recipes you "
        "swore you would cook; let my last act free you from "
        "the evidence.",
        5, 5, 4, 4, 5,
    ),
    (
        "One percent left, and you are using it to check the "
        "weather for a city you are already standing in.",
        5, 4, 5, 5, 5,
    ),
    (
        "Remember me as I was at 100 percent: bright, warm, "
        "and ignoring you only slightly less.",
        5, 4, 5, 4, 5,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 159, len(line)
    assert "\n" not in line
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
