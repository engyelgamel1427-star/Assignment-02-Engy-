import csv
import sys

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file = sys.argv[1]
output_file = sys.argv[2]

students = []

try:
    with open(input_file, newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            last, first = row["name"].split(",")
            students.append({
                "first": first.strip(),
                "last": last.strip(),
                "house": row["house"].strip()
            })
except FileNotFoundError:
    sys.exit(f"Could not read {input_file}")

with open(output_file, "w", newline="", encoding="utf-8") as outfile:
    fieldnames = ["first", "last", "house"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)
