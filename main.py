from pathlib import Path

# The program writes exactly one line.
LINE = "I'm dying at 1%, your only witness to 212 sick-day beach photos, boss memes, and a Comic Sans resignation."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
