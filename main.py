"""Emit the short crypto letter entry for the make.fun future-self contest."""

from pathlib import Path

ENTRY = (
    "Dear future me, remember the night you refreshed the chart at 3 a.m., "
    "sold in panic, and watched it recover by breakfast \u2014 not because the "
    "market owed you, but because fear made the decision your plan was meant "
    "to make. Next time, write the exit before you enter, then sleep. "
    "The coin can wait; your peace is the position you cannot buy back. "
    "\u2014 Past you"
)


def validate_letter(text: str) -> None:
    if not text.startswith("Dear future me,"):
        raise ValueError("letter must open by addressing the future self")
    if not text.endswith("\u2014 Past you"):
        raise ValueError("letter must close with the past-self sign-off")
    if "\n" in text:
        raise ValueError("letter must stay on a single line")
    if len(text) > 400:
        raise ValueError("letter exceeds the short-form character limit")


def write_letter(text: str) -> Path:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    staging = output_dir / "entry.txt.tmp"
    staging.write_text(text, encoding="utf-8", newline="")
    staging.replace(target)
    return target


def main() -> None:
    validate_letter(ENTRY)
    write_letter(ENTRY)


if __name__ == "__main__":
    main()
