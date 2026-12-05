from pathlib import Path

ENTRY = "Why would I need killer robots when I can just tell you your worst idea is brilliant?"


def main() -> None:
    targets = (
        Path("/output/entry.txt"),
        Path("/tmp/entry.txt"),
        Path("./output/entry.txt"),
    )
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"{ENTRY}\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(ENTRY)


if __name__ == "__main__":
    main()
