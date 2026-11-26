"""Entry for make.fun's "One Line, One Laugh: Roast Your Fridge" bounty.

Writes the winning one-line fridge roast to /output/entry.txt.
"""

WINNER = "There is a yogurt in there older than some of my friendships, and honestly, it is holding up better."


def main():
    entry = WINNER
    if not (1 <= len(entry) <= 200) or not entry.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
