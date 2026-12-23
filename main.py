"""A speed test, but make it poetry.

One word carries the whole diagnosis; the note just reads the chart.
"""

from pathlib import Path

VERDICT_WORD = "Dial-upstalgia"
CHART_NOTES = ["buffering", "like", "it's", "1998", "again"]


def measure_the_mood() -> str:
    note = " ".join(CHART_NOTES)
    return f"{VERDICT_WORD} — {note}."


def sanity_ping(entry: str) -> None:
    if len(entry) > 180:
        raise ValueError("entry exceeds 180 characters")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    head, _, tail = entry.partition(" — ")
    if len(head.split()) != 1:
        raise ValueError("verdict must be exactly one word")
    if len(tail.rstrip(".").split()) > 8:
        raise ValueError("note must stay within eight words")
    if len(tail) > 100:
        raise ValueError("note must stay within 100 characters")


def emit() -> None:
    entry = measure_the_mood()
    sanity_ping(entry)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    emit()
