from pymongo import MongoClient
import csv

client = MongoClient("mongodb://localhost:27017/")
db = client["student_indexing_research"]

collections = {
    "A_No_Additional_Index": db["students_A"],
    "B_Single_Field_Index": db["students_B"],
    "C_Compound_Index": db["students_C"]
}

results = []

print("\n========== STORAGE RESULTS ==========")

for config_name, collection in collections.items():

    stats = db.command("collStats", collection.name)

    result = {
        "configuration": config_name,
        "document_count": stats["count"],
        "number_of_indexes": stats["nindexes"],
        "collection_size_MB": round(stats["size"] / (1024 * 1024), 3),
        "storage_size_MB": round(stats["storageSize"] / (1024 * 1024), 3),
        "index_size_MB": round(stats["totalIndexSize"] / (1024 * 1024), 3),
        "total_size_MB": round(
            (stats["storageSize"] + stats["totalIndexSize"]) / (1024 * 1024), 3
        )
    }

    results.append(result)

    print(result)

with open("storage_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nStorage results saved to storage_summary.csv")

client.close()