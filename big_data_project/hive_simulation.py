import sqlite3
import pandas as pd
import os

# Simulate Hive Database using SQLite
DB_FILE = 'big_data_project/hive_metastore.db'

def setup_database():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Create Tables (Managed Tables in Hive)
    cursor.execute('''
        CREATE TABLE movies (
            movieId INTEGER PRIMARY KEY,
            title TEXT,
            genres TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE users (
            userId INTEGER PRIMARY KEY,
            gender TEXT,
            age INTEGER
        )
    ''')

    cursor.execute('''
        CREATE TABLE ratings (
            userId INTEGER,
            movieId INTEGER,
            rating REAL,
            timestamp INTEGER
        )
    ''')

    conn.commit()
    conn.close()
    print("Hive Metastore (SQLite) initialized.")

def load_data():
    conn = sqlite3.connect(DB_FILE)

    # Load CSVs into DataFrames then to SQL (Simulating 'LOAD DATA INPATH')
    movies_df = pd.read_csv('big_data_project/data/movies.csv')
    users_df = pd.read_csv('big_data_project/data/users.csv')
    ratings_df = pd.read_csv('big_data_project/data/ratings.csv')

    movies_df.to_sql('movies', conn, if_exists='append', index=False)
    users_df.to_sql('users', conn, if_exists='append', index=False)
    ratings_df.to_sql('ratings', conn, if_exists='append', index=False)

    conn.commit()
    conn.close()
    print("Data Loaded into Tables.")

def run_hive_queries():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    print("\n--- Query 1: Average Rating per Movie (Top 5) ---")
    # Note: SQLite doesn't have 'LATERAL VIEW EXPLODE' like Hive, so we do a simple approximation
    # In real Hive: SELECT genre, AVG(rating) FROM movies LATERAL VIEW explode(split(genres, '\\|')) t as genre JOIN ratings ON ...
    # Here we will just calculate avg rating for movies, and join. (Handling multi-value genres in pure SQL is hard in SQLite)

    query1 = """
        SELECT m.title, AVG(r.rating) as avg_rating, COUNT(r.rating) as num_ratings
        FROM movies m
        JOIN ratings r ON m.movieId = r.movieId
        GROUP BY m.title
        HAVING num_ratings > 5
        ORDER BY avg_rating DESC
        LIMIT 5
    """
    print("Executing: Find Top 5 movies by average rating (with > 5 ratings)")
    cursor.execute(query1)
    for row in cursor.fetchall():
        print(row)

    print("\n--- Query 2: Activity by User Gender ---")
    query2 = """
        SELECT u.gender, COUNT(*) as total_ratings, AVG(r.rating) as avg_given_rating
        FROM users u
        JOIN ratings r ON u.userId = r.userId
        GROUP BY u.gender
    """
    cursor.execute(query2)
    for row in cursor.fetchall():
        print(row)

    conn.close()

if __name__ == "__main__":
    setup_database()
    load_data()
    run_hive_queries()
