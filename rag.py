import chromadb
from sentence_transformers import SentenceTransformer
import os

print("Loading embedding model... (first time takes 1-2 min, be patient)")
model = SentenceTransformer('all-MiniLM-L6-v2')

client = chromadb.Client()
collection = client.get_or_create_collection("smartcampus_vit")

def load_documents():
    docs = []
    data_dir = "data"

    for filename in os.listdir(data_dir):
        if filename.endswith(('.txt', '.pdf')):
            filepath = os.path.join(data_dir, filename)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()

            # Split into chunks of ~150 words
            words = text.split()
            chunk_size = 150
            for i in range(0, len(words), chunk_size):
                chunk = ' '.join(words[i:i + chunk_size])
                docs.append({'text': chunk, 'source': filename})

    return docs

def build_index():
    # Clear old data first
    try:
        existing = collection.get()
        if existing['ids']:
            collection.delete(ids=existing['ids'])
    except:
        pass

    docs = load_documents()

    for i, doc in enumerate(docs):
        embedding = model.encode(doc['text']).tolist()
        collection.add(
            documents=[doc['text']],
            embeddings=[embedding],
            ids=[f"doc_{i}"],
            metadatas=[{'source': doc['source']}]
        )

    print(f"✅ Indexed {len(docs)} chunks from VIT data")

def retrieve(query: str, top_k: int = 4) -> str:
    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    chunks = results['documents'][0]
    return "\n\n".join(chunks)

if __name__ == "__main__":
    build_index()
    print("\n--- TEST 1: Exam dates ---")
    print(retrieve("when is mid semester exam?")[:300])
    print("\n--- TEST 2: Syllabus ---")
    print(retrieve("what is in web development subject?")[:300])
    print("\n--- TEST 3: Holidays ---")
    print(retrieve("what holidays are coming?")[:300])