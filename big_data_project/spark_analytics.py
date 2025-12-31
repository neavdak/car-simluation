from pyspark.sql import SparkSession
from pyspark.sql.functions import col, split, explode, avg, count

def run_spark_analytics():
    # Initialize Spark Session
    # In a real cluster, you would configure master to 'yarn' or 'spark://...'
    spark = SparkSession.builder \
        .appName("MovieLensAnalytics") \
        .master("local[*]") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("ERROR")

    print("Spark Session Created.")

    # Load Data
    movies_df = spark.read.csv("big_data_project/data/movies.csv", header=True, inferSchema=True)
    users_df = spark.read.csv("big_data_project/data/users.csv", header=True, inferSchema=True)
    ratings_df = spark.read.csv("big_data_project/data/ratings.csv", header=True, inferSchema=True)

    print("Data Loaded into Spark DataFrames.")
    movies_df.show(5)
    ratings_df.show(5)

    # Analysis 1: Average Rating per Movie (Top 10)
    print("\n--- Top 10 Movies by Average Rating ---")
    avg_ratings = ratings_df.groupBy("movieId") \
        .agg(avg("rating").alias("avg_rating"), count("rating").alias("count")) \
        .filter(col("count") > 5) \
        .join(movies_df, "movieId") \
        .select("title", "avg_rating", "count") \
        .orderBy(col("avg_rating").desc())

    avg_ratings.show(10, truncate=False)

    # Analysis 2: Average Rating per Genre
    print("\n--- Average Rating per Genre ---")
    # Explode genres because they are pipe-separated "Action|Adventure"
    movies_exploded = movies_df.withColumn("genre", explode(split(col("genres"), "\\|")))

    genre_ratings = movies_exploded.join(ratings_df, "movieId") \
        .groupBy("genre") \
        .agg(avg("rating").alias("avg_rating"), count("rating").alias("count")) \
        .orderBy(col("avg_rating").desc())

    genre_ratings.show()

    # Analysis 3: Resilient Distributed Datasets (RDD) Demonstration
    print("\n--- RDD Transformation Demo: Count Ratings per User (Top 5) ---")
    ratings_rdd = ratings_df.rdd
    # Map: (userId, 1) -> ReduceByKey: sum -> Sort
    user_counts = ratings_rdd.map(lambda row: (row.userId, 1)) \
        .reduceByKey(lambda a, b: a + b) \
        .sortBy(lambda x: x[1], ascending=False)

    print("Top 5 Users by Number of Ratings:")
    for user, count_val in user_counts.take(5):
        print(f"User {user}: {count_val} ratings")

    spark.stop()

if __name__ == "__main__":
    run_spark_analytics()
