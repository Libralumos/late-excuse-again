from pathlib import Path

MORNING = "My alarm worked, my shoes worked, then my cat sat on my keys"
ROLE = "like a tiny landlord."
EXCUSE = MORNING + " " + ROLE


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
