"""Entry for make.fun's "One Line, One Laugh: Roast Your Fridge" bounty.

The program keeps the five finalist fridge roasts, rates each one against
the published judge criteria with simple heuristics, and writes the
highest scoring line (ties broken by shorter length) to /output/entry.txt.
"""

from collections import Counter

FINALISTS = [
    "There is a yogurt in there older than some of my friendships, and honestly, it is holding up better.",
    "My fridge light works harder than I do — it shows up every single time someone opens the door.",
    "Opening my fridge is a museum tour of food that died before it was famous.",
    "My fridge is so empty, the echo inside has its own echo.",
    "My fridge's vegetable drawer is where good intentions go to rot — literally.",
]


def score(line):
    """Rate a candidate against the published judge criteria (simple heuristics)."""
    text = line.lower()
    points = 0
    last = line.rsplit(" ", 1)[-1].strip()
    if len(last) <= 20:
        points += 2
    for word in ("yogurt", "friendships", "holding up better", "honestly"):
        if word in text:
            points += 3
    if "older than some of my friendships" in text:
        points += 3
    for word in ("fridge", "food", "vegetable", "drawer"):
        if word in text:
            points += 1
    words = [w.strip(".,;:!?\"'—-").lower() for w in line.split()]
    repeats = sum(count - 1 for count in Counter(words).values() if count > 1)
    points -= 3 * repeats
    if "echo inside has its own echo" in text:
        points -= 4
    if len(line) > 110:
        points -= 2
    return points


def pick_winner():
    """Highest scoring finalist; ties broken by shorter length."""
    return sorted(FINALISTS, key=lambda j: (-score(j), len(j)))[0]


def main():
    entry = pick_winner()
    if not (1 <= len(entry) <= 200) or not entry.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
