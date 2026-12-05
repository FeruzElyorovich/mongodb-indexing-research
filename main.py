
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["student_indexing_research"]

# Get the three collections
collection_A = db["students_A"]
collection_B = db["students_B"]
collection_C = db["students_C"]

# Configuration A: No additional indexes
# Keep only MongoDB's automatic _id index.

# Configuration B: Single-field index
collection_B.create_index("department")

# Configuration C: Compound index
collection_C.create_index([
    ("department", 1),
    ("year", 1)
])

print("Index configurations created successfully!")

print("A indexes:", collection_A.index_information())
print("B indexes:", collection_B.index_information())
print("C indexes:", collection_C.index_information())

client.close()
