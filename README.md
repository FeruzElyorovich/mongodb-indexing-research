# Database Query Performance Optimization Using MongoDB Indexing Techniques

## Project Overview

This project investigates how different MongoDB indexing configurations affect query execution performance, insertion performance, and storage consumption.

The experiment uses a synthetic student database containing 100,000 records and compares three indexing configurations.

## Indexing Configurations

- **Configuration A:** No additional indexes (MongoDB default `_id` index only).
- **Configuration B:** Single-field ascending index on `department`.
- **Configuration C:** Compound ascending index on `department` and `year`.

## Technologies Used

- MongoDB Community Server 9.0.8
- Python 3.13.6
- PyMongo 4.20.2
- Pandas 3.1.2
- Matplotlib 3.11.2

## Project Files

| File | Description |
|---|---|
| `generate_data.py` | Generates synthetic student records |
| `main.py` | Creates the three indexing configurations |
| `benchmark.py` | Measures query performance |
| `insertion_test.py` | Measures insertion performance |
| `storage_test.py` | Measures storage consumption |
| `test_indexes.py` | Retrieves MongoDB execution statistics |
| `plot_results.py` | Generates performance graphs |
| `requirements.txt` | Lists required Python packages |

## Experimental Results

The repository includes raw benchmark data, summary CSV files, and graphs for:

- Query execution performance
- Insertion performance
- Storage consumption

## Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Database Requirements

MongoDB Community Server must be installed and running locally. The database and collections must be populated with the experimental dataset before running the benchmark scripts.

## Research Scope

The experiment evaluates the trade-offs between query performance, insertion performance, and storage consumption across the three indexing configurations.
