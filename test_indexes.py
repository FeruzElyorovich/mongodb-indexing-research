
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["student_indexing_research"]

collections = {
    "A": db["students_A"],
    "B": db["students_B"],
    "C": db["students_C"]
}

queries = {
    "Q1": {"department": "Computer Science"},
    "Q2": {"department": "Computer Science", "year": 2}
}

for config_name, collection in collections.items():
    print(f"\nCONFIGURATION {config_name}")

    for query_name, query in queries.items():
        result = db.command(
    "explain",
    {
        "find": collection.name,
        "filter": query
    },
    verbosity="executionStats"
)

        stats = result["executionStats"]

        print(f"\n{query_name}: {query}")
        print("Execution time:", stats["executionTimeMillis"], "ms")
        print("Documents examined:", stats["totalDocsExamined"])
        print("Index keys examined:", stats["totalKeysExamined"])

client.close()
