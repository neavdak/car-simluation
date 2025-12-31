#!/usr/bin/env python3
import sys
import csv

def mapper():
    # Read from standard input
    reader = csv.reader(sys.stdin)
    try:
        header = next(reader) # Skip header if present
        # In a real MapReduce job, we might not have a single header,
        # but here we are streaming a single file.
        # Check if the first row looks like a header
        if header[0] == 'userId':
            pass
        else:
            # If it's not a header (unlikely given generate_data.py), process it
            print(f"{header[1]}\t{header[2]}")
    except StopIteration:
        pass

    for row in reader:
        if len(row) >= 3:
            movie_id = row[1]
            rating = row[2]
            print(f"{movie_id}\t{rating}")

if __name__ == "__main__":
    mapper()
