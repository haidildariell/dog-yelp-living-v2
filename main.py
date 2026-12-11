"""Your Dog's One-Line Yelp Review of Living With You (v2).

Evolution of the standing entry (coffee table / underfoot / blue rug,
7 years): sharper angle - the dog now naps in the stepping lane on
purpose, because the apology is paid in cheese.
"""

RATING = "\u2605\u2605\u2605\u2605\u2606"
REVIEW = (
    "She has stepped on my paw by the blue rug for 7 years and "
    "apologizes with cheese \u2014 I now nap there on purpose; "
    "the rent is paid in cheddar."
)
ENTRY = RATING + " " + REVIEW


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
