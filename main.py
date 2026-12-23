"""Santa's Backup Reindeer: The One-Line Naming Contest (make.fun).

Names Rudolph's backup in one breath: Dimothy, whose nose glows
just enough to find the sleigh after it leaves. Second editing
pass cut an earlier "understudy" framing and a weekday joke so
the name itself carries the wit and the last clause twists.
"""

# Naming in two beats: the name, then the useless glow.
NAME = "Rudolph's backup is Dimothy"
GLOW = "his nose glows just enough to find the sleigh after it leaves."
LINE = f"{NAME} — {GLOW}"

# Gate: one UTF-8 line of 1-160 characters, not only whitespace.
assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
