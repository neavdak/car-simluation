#!/bin/bash
echo "Running MapReduce Job Simulation..."
echo "Input: big_data_project/data/ratings.csv"

# Simulate Hadoop Streaming
# cat input | mapper | sort | reducer
cat big_data_project/data/ratings.csv | ./big_data_project/mapper.py | sort -k1,1 | ./big_data_project/reducer.py > big_data_project/mapreduce_output.txt

echo "Job Complete. Output saved to big_data_project/mapreduce_output.txt"
echo "Top 5 Movies by Average Rating (Preview):"
sort -k2 -nr big_data_project/mapreduce_output.txt | head -n 5
