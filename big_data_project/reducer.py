#!/usr/bin/env python3
import sys

def reducer():
    current_movie = None
    current_rating_sum = 0
    current_count = 0

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        try:
            movie_id, rating = line.split('\t')
            rating = float(rating)
        except ValueError:
            continue

        if current_movie == movie_id:
            current_rating_sum += rating
            current_count += 1
        else:
            if current_movie:
                # Output result for previous movie
                avg_rating = current_rating_sum / current_count
                print(f"{current_movie}\t{avg_rating:.2f}")

            current_movie = movie_id
            current_rating_sum = rating
            current_count = 1

    # Output the last movie
    if current_movie:
        avg_rating = current_rating_sum / current_count
        print(f"{current_movie}\t{avg_rating:.2f}")

if __name__ == "__main__":
    reducer()
