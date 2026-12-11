"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "It works on my machine because checkout only appears on mouse-hover "
    "— at 9:04 a.m. the CEO double-tapped her iPad, and the Buy button "
    "politely declined to exist."
)


def main() -> None:
    # Gate guard: exactly one line, 1-200 characters, never blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
