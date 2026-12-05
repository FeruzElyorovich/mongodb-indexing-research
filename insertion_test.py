
from pymongo import MongoClient
from time import perf_counter
from statistics import mean, median
import random
import csv

client = MongoClient("mongodb://localhost:27017/")
db = client["student_indexing_research"]

collections = {
    "A_No_Additional_Index": db["students_A"],
    "B_Single_Field_Index": db["students_B"],
    "C_Compound_Index": db["students_C"]
}

departments = [
    "Computer Science",
    "Information Technology",
    "Cyber Security",
    "Software Engineering",
    "Data Science"
]

ROUND_COUNT = 5
BATCH_SIZE = 5000

results = []

for round_number in range(1, ROUND_COUNT + 1):

    # Generate the same 5,000 records for all configurations
    random.seed(1000 + round_number)

    students = []

    start_id = 100001 + (round_number - 1) * BATCH_SIZE

    for student_id in range(start_id, start_id + BATCH_SIZE):
        students.append({
            "student_id": student_id,
            "name": f"Student {student_id}",
            "email": f"student{student_id}@example.com",
            "department": random.choice(departments),
            "year": random.randint(1, 4),
            "gpa": round(random.uniform(2.0, 4.0), 2),
            "enrollment_status": random.choice(
                ["Active", "Inactive"]
            )
        })

    jobs = list(collections.items())
    random.shuffle(jobs)

    print(f"\nROUND {round_number}/{ROUND_COUNT}")

    for config_name, collection in jobs:

        start_time = perf_counter()

        collection.insert_many(students.copy())

        end_time = perf_counter()

        elapsed_ms = (end_time - start_time) * 1000

        results.append({
            "configuration": config_name,
            "round": round_number,
            "insertion_time_ms": round(elapsed_ms, 3),
            "documents_inserted": BATCH_SIZE
        })

        print(config_name, round(elapsed_ms, 3), "ms")

        # Remove test records before the next round
        collection.delete_many({
            "student_id": {
                "$gte": start_id,
                "$lt": start_id + BATCH_SIZE
            }
        })

# Calculate average and median
summary = []

for config_name in collections:

    times = [
        result["insertion_time_ms"]
        for result in results
        if result["configuration"] == config_name
    ]

    summary.append({
        "configuration": config_name,
        "average_insertion_ms": round(mean(times), 3),
        "median_insertion_ms": round(median(times), 3)
    })

# Save individual results
with open("insertion_raw.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

# Save summary
with open("insertion_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=summary[0].keys())
    writer.writeheader()
    writer.writerows(summary)

print("\n========== INSERTION SUMMARY ==========")

for result in summary:
    print(result)

print("\nInsertion experiment completed!")
print("Results saved to insertion_raw.csv and insertion_summary.csv")

client.close()
