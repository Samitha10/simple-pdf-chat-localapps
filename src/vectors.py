from qdrant_client import QdrantClient

# Initialize fastembed-enabled in-memory client
client = QdrantClient(":memory:", model_name="BAAI/bge-small-en-v1.5")


def add_texts_to_collection(
    collection_name: str,
    texts: list[str],
    client: QdrantClient = client,
):
    """Directly adds a list of raw text strings to a collection.

    - No PointStruct creation.
    - No ID generation (Qdrant creates auto-incremented/UUID ids automatically).
    - Auto-embeds using FastEmbed.
    """
    # Ensure collection exists configured for fastembed
    if not client.collection_exists(collection_name):
        client.create_collection(
            collection_name=collection_name,
            vectors_config=client.get_fastembed_vector_params(),
        )

    # Pass raw strings directly to 'documents' with zero explicit IDs
    rs = client.add(
        collection_name=collection_name,
        documents=texts,
    )
    if rs:
        return True
    if not rs:
        return False


def search(query: str, collection_name: str):
    search_result = client.query(collection_name, query, limit=3)
    return search_result
