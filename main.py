from pathlib import Path

ENTRY = "Sorry I'm late—my cat silenced my alarm, then sat on my shoes like it was conducting my performance review."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
