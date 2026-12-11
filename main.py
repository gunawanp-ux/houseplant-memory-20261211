"""One-line note from a neglected houseplant."""
import os

TEXT = (
    "Thank you for remembering me today — I've kept your place by the "
    "window, dropped only three leaves in your honour, and taught the "
    "dry soil to crack in Morse code for 'water'."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
