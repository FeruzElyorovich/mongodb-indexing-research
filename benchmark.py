
from pymongo import MongoClient
from time import perf_counter
from statistics import mean, median
import csv
import random

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["student_indexing_research"]

# Three indexing configurations
collections = {
    "A_No_Additional_Index": db["students_A"],
    "B_Single_Field_Index": db["students_B"],
    "C_Compound_Index": db["students_C"]
}

# Two test queries
queries = {
    "Q1_Department": {"department": "Computer Science"},
    "Q2_Department_And_Year": {
        "department": "Computer Science",
        "year": 2
    }
}

WARMUP_RUNS = 3
TEST_RUNS = 30

raw_results = []
summary_results = []

# Warm-up runs
print("Starting warm-up...")

for config_name, collection in collections.items():
    for query_name, query in queries.items():
        for _ in range(WARMUP_RUNS):
            list(collection.find(query))

print("Warm-up completed.")

# Prepare all benchmark combinations
jobs = []

for config_name, collection in collections.items():
    for query_name, query in queries.items():
        jobs.append((config_name, collection, query_name, query))

# Measure query performance
print("\nStarting benchmark...")

for run_number in range(1, TEST_RUNS + 1):

    # Vary the execution order to reduce order-related bias
    random.shuffle(jobs)

    for config_name, collection, query_name, query in jobs:

        start_time = perf_counter()

        documents = list(collection.find(query))

        end_time = perf_counter()

        elapsed_ms = (end_time - start_time) * 1000

        raw_results.append({
            "configuration": config_name,
            "query": query_name,
            "run": run_number,
            "execution_time_ms": round(elapsed_ms, 3),
            "documents_returned": len(documents)
        })

    print(f"Completed run {run_number}/{TEST_RUNS}")

# Calculate average and median
for config_name in collections:
    for query_name in queries:

        times = [
            result["execution_time_ms"]
            for result in raw_results
            if result["configuration"] == config_name
            and result["query"] == query_name
        ]

        returned_counts = [
            result["documents_returned"]
            for result in raw_results
            if result["configuration"] == config_name
            and result["query"] == query_name
        ]

        summary_results.append({
            "configuration": config_name,
            "query": query_name,
            "average_ms": round(mean(times), 3),
            "median_ms": round(median(times), 3),
            "documents_returned": returned_counts[0]
        })

# Save individual measurements
with open("benchmark_raw.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=raw_results[0].keys())
    writer.writeheader()
    writer.writerows(raw_results)

# Save summary measurements
with open("benchmark_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=summary_results[0].keys())
    writer.writeheader()
    writer.writerows(summary_results)

# Display results
print("\n========== BENCHMARK SUMMARY ==========")

for result in summary_results:
    print(f"\n{result['configuration']}")
    print("Query:", result["query"])
    print("Average:", result["average_ms"], "ms")
    print("Median:", result["median_ms"], "ms")
    print("Documents returned:", result["documents_returned"])

print("\nBenchmark completed successfully!")
print("Results saved to benchmark_raw.csv and benchmark_summary.csv")

client.close()
