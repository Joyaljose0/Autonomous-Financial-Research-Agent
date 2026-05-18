import chromadb

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("ara_memory")

def search_memory(query: str, top_k: int = 3):
    try:
        results = collection.query(
            query_texts=[query],
            n_results=top_k
        )
        return results
    except Exception as e:
        return {"error": str(e)}

def store_memory(content: str, metadata: dict):
    try:
        doc_id = f"doc_{abs(hash(content))}"
        collection.add(
            documents=[content],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return {"stored": True, "id": doc_id}
    except Exception as e:
        return {"error": str(e)}
