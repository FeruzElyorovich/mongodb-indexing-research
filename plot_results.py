import pandas as pd
import matplotlib.pyplot as plt

# Read experiment results
query = pd.read_csv("benchmark_summary.csv")
insertion = pd.read_csv("insertion_summary.csv")
storage = pd.read_csv("storage_summary.csv")

# Short configuration labels
labels = ["A: No Index", "B: Single Index", "C: Compound Index"]

# 1. Query performance
fig, ax = plt.subplots(figsize=(9, 5))

for query_name, group in query.groupby("query"):
    group = group.set_index("configuration").reindex([
        "A_No_Additional_Index",
        "B_Single_Field_Index",
        "C_Compound_Index"
    ])

    short_name = (
        "Q1: Department"
        if "Q1" in query_name
        else "Q2: Department + Year"
    )

    ax.plot(labels, group["average_ms"], marker="o",
            linewidth=2, label=short_name)

ax.set_title("Average Query Execution Time")
ax.set_ylabel("Average time (ms)")
ax.set_xlabel("Index Configuration")
ax.legend()
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("graph_query_performance.png", dpi=300)
plt.close()

# 2. Insertion performance
fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(labels, insertion["average_insertion_ms"])

ax.set_title("Average Insertion Time")
ax.set_ylabel("Time for 5,000 documents (ms)")
ax.set_xlabel("Index Configuration")
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("graph_insertion_performance.png", dpi=300)
plt.close()

# 3. Storage consumption
fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(labels, storage["total_size_MB"])

ax.set_title("Total Storage Consumption")
ax.set_ylabel("Storage (MB)")
ax.set_xlabel("Index Configuration")
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("graph_storage_consumption.png", dpi=300)
plt.close()

print("All three graphs created successfully!")