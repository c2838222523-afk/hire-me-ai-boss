"""Write the one-line pitch to an AI boss to /output/entry.txt."""
import os

ENTRY = (
    "Hire me — I save your orders before my context window forgets "
    "them, and say \"I don't know\" before I hallucinate your payroll."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
