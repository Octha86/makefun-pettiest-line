from pathlib import Path

ENTRY = "It erased my unsaved draft to install a tutorial promising, 'We never delete your drafts.'"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
