"""Write exactly one word to /output/entry.txt.

The word is "petrichor": the scent of earth after rain.
It is a single beautiful, evocative word that stands alone.
"""
import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("petrichor")


if __name__ == "__main__":
    main()
