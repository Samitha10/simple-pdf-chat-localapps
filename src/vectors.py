from statistics import mode
from qdrant_client import QdrantClient, models

# Initialize the client
# client = QdrantClient("localhost", port=6333)  # For production
client = QdrantClient(
    ":memory:", model_name="BAAI/bge-small-en-v1.5"
)  # For experimentation


def add_collection(docs: list):
    client.add(collection_name="vectors", documents=docs)


def search(query: str):
    search_result = client.query(collection_name="vectors", query_text=query)
    return search_result
