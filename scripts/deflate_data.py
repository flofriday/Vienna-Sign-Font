#!/usr/bin/env -S uv run --script
# /// script
# dependencies = []
# ///

import csv
import json
from pathlib import Path

INPUT_FILE = Path(__file__).resolve().parent.parent / "data" / "ADRESSENOGD.csv"
OUTPUT_FILE = Path(__file__).resolve().parent.parent / "data" / "streetnumbers.json"

def main():

    street_numbers = dict()

    with open(INPUT_FILE) as f:
        reader = csv.reader(f, delimiter=',')

        # header:
        fields = next(reader)
        street_indx = fields.index("NAME_STR")
        start_indx = fields.index("ONR_VON")
        end_indx = fields.index("ONR_BIS")


        for row in reader:
            street, start, end = row[street_indx].strip(), row[start_indx], row[end_indx]
            if street == "":
                print(f"Invalid row (no street): {row}")
                continue

            if not is_int(start):
                print(f"Start not a number '{start}'")
                continue

            if end != "":
                continue

            start = int(start)

            street_numbers[street] = street_numbers.get(street, []) + [start]

    for key in street_numbers.keys():
        street_numbers[key] = sorted(set(street_numbers[key]))

    with open(OUTPUT_FILE, "w") as f:
        json.dump(street_numbers, f, indent=0)

def is_int(s: str) -> bool:
    try:
        int(s)
        return True
    except ValueError as e:
        return False



if __name__ == "__main__":
    main()
