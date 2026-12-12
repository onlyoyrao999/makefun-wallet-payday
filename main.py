#!/usr/bin/env python3
"""Write one honest line from a wallet the day after payday."""

import os

LINE = (
    "On Friday you introduced me as 'finally comfortable'; then $1,400 "
    "rent, a $47 Steam sale and $23 emergency sushi left me holding "
    "$6.18, a bus token, and confidence I can't spend."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
