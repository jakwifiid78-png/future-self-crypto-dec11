"""Letter to Your Future Self: One Crypto Lesson entry for make.fun."""
import os

# One short letter, 353 characters, no trailing newline (entry text).
ENTRY = (
    "Dear future me, remember the night you refreshed the chart at 3 a.m., "
    "sold in panic, and watched it recover by breakfast \u2014 not because the "
    "market owed you, but because fear made the decision your plan was meant "
    "to make. Next time, write the exit before you enter, then sleep. "
    "The coin can wait; your peace is the position you cannot buy back. "
    "\u2014 Past you"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
