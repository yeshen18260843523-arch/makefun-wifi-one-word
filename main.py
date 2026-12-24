"""Coining a word for the special misery of almost-loading.

Speed tests give numbers. Numbers lie politely. What a person staring
at a frozen spinner actually needs is vocabulary, so this module mints
one word and files it with a short field note.
"""

from dataclasses import dataclass
from pathlib import Path

NOTE_WORD_LIMIT = 8
NOTE_CHAR_LIMIT = 100
TOTAL_CHAR_LIMIT = 180
DESTINATION = Path("/output/entry.txt")


@dataclass(frozen=True)
class SpeedVerdict:
    """An invented word plus the evidence gathered while waiting."""

    coined_word: str
    field_note: str

    def render(self) -> str:
        return f"{self.coined_word} — {self.field_note}"

    def check(self) -> str:
        rendered = self.render()
        if not self.coined_word or not self.field_note:
            raise ValueError("a verdict needs both a word and its evidence")
        if "\n" in rendered or rendered != rendered.strip():
            raise ValueError("the verdict must sit on one tidy line")
        if " " in self.coined_word:
            raise ValueError("the contest asks for one word, not a committee")
        if len(self.field_note.split()) > NOTE_WORD_LIMIT:
            raise ValueError(f"field note exceeds {NOTE_WORD_LIMIT} words")
        if len(self.field_note) > NOTE_CHAR_LIMIT:
            raise ValueError(f"field note exceeds {NOTE_CHAR_LIMIT} characters")
        if len(rendered) > TOTAL_CHAR_LIMIT:
            raise ValueError(f"verdict exceeds {TOTAL_CHAR_LIMIT} characters")
        # Topic check: the coined word itself must evoke the stall.
        if "lag" not in self.coined_word.lower():
            raise ValueError("the coined word should name the lag it describes")
        if not self.coined_word.isalpha():
            raise ValueError("a coined word is letters only, no digits or symbols")
        return rendered


TODAYS_VERDICT = SpeedVerdict(
    coined_word="Lagglacier",
    field_note="moving slower than ice, louder than dial-up",
)


def main() -> None:
    entry = TODAYS_VERDICT.check()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
