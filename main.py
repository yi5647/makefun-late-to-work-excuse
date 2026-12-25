"""Late-to-work excuse — make.fun one-line entry.

Writes one punchy line, an excuse for being late to work,
to /output/entry.txt. The alarm-clock relationship framing
is instantly speakable in an office and needs no setup:
it screams, I snooze, we both pretend it will change.
Revised: "tomorrow will be different" closes the loop the
way a real snooze-button promise does, instead of ending
on the alarm itself.
"""
import os

ENTRY = (
    "I'm late because my alarm and I are in a toxic "
    "relationship: it screams, I snooze, and we both pretend "
    "tomorrow will be different."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
