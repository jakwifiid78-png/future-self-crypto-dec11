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


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
