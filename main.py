# One line from a suitcase after the trip.
import os

LINE = (
    "You promised me light travel, then stuffed me with three coats, "
    "a kettle, and a souvenir snow globe—I still rattle when you dream of airports."
)

if __name__ == "__main__":
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
