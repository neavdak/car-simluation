import csv
import random
import os

def generate_movies(num_movies=50):
    genres_list = ["Action", "Adventure", "Comedy", "Drama", "Sci-Fi", "Thriller", "Horror", "Romance"]
    movies = []
    print(f"Generating {num_movies} movies...")
    for i in range(1, num_movies + 1):
        title = f"Movie_{i}"
        genres = "|".join(random.sample(genres_list, k=random.randint(1, 3)))
        movies.append([i, title, genres])

    with open('big_data_project/data/movies.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["movieId", "title", "genres"])
        writer.writerows(movies)

def generate_users(num_users=20):
    users = []
    print(f"Generating {num_users} users...")
    for i in range(1, num_users + 1):
        gender = random.choice(["M", "F"])
        age = random.randint(18, 65)
        users.append([i, gender, age])

    with open('big_data_project/data/users.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["userId", "gender", "age"])
        writer.writerows(users)

def generate_ratings(num_users=20, num_movies=50, num_ratings=500):
    ratings = []
    print(f"Generating {num_ratings} ratings...")
    for _ in range(num_ratings):
        user_id = random.randint(1, num_users)
        movie_id = random.randint(1, num_movies)
        rating = round(random.uniform(0.5, 5.0), 1)
        timestamp = random.randint(1600000000, 1700000000)
        ratings.append([user_id, movie_id, rating, timestamp])

    with open('big_data_project/data/ratings.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["userId", "movieId", "rating", "timestamp"])
        writer.writerows(ratings)

if __name__ == "__main__":
    if not os.path.exists("big_data_project/data"):
        os.makedirs("big_data_project/data")

    num_m = 50
    num_u = 20
    generate_movies(num_m)
    generate_users(num_u)
    generate_ratings(num_u, num_m, 1000)
    print("Data generation complete.")
