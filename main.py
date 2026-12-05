"""Write exactly one word to /output/entry.txt.

The word is "petrichor": the scent of earth after rain.
It is a single beautiful, evocative word that stands alone.
"""
import os


WORD = "petrichor"


def main():
    assert WORD and " " not in WORD and "\n" not in WORD
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
