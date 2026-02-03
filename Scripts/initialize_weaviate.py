import pandas as pd
import weaviate
import numpy as np

# Initialize Weaviate client
client = weaviate.Client("http://localhost:8080")  # Update URL if hosted remotely

# Read CSV file
csv_file_path = "courses.csv"
data = pd.read_csv(csv_file_path)

# Ensure the schema is already initialized
schema = {
    "class": "Course",
    "properties": [
        {"name": "title", "dataType": ["text"]},
        {"name": "description", "dataType": ["text"]},
        {"name": "embedding", "dataType": ["number[]"]},
    ],
    "vectorizer": "none",
}
if not client.schema.contains({"class": "Course"}):
    client.schema.create_class(schema)

# Add each row in the CSV to Weaviate
for _, row in data.iterrows():
    # Ensure embedding is loaded correctly as a list of numbers
    embedding = eval(row["embedding"]) if isinstance(row["embedding"], str) else row["embedding"]

    # Add data to Weaviate
    try:
        client.data_object.create(
            {
                "title": row["title"],
                "description": row["description"],
                "embedding": embedding,
            },
            "Course",
        )
        print(f"Uploaded course: {row['title']}")
    except Exception as e:
        print
