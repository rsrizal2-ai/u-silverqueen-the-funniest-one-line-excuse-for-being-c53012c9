# Draft candidates:
# - GPS said "recalculating" with such confidence I assumed it had a plan.
# - The lift stopped at every floor like it was introducing me to the building.
# - My keys staged a very committed game of hide-and-seek.
# - Map shortcut (chosen): believable enough to send, dry voice, the
#   "three new neighbourhoods" turn is the laugh; readable at a glance.
# Self-review: one line, 103/140 chars, no meanness, specific dry voice.
import os

ENTRY = "Sorry I'm late \u2014 I took the shortcut my map swore by, and I now know three new neighbourhoods by heart."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
