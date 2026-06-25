# build_vector_db.py

from rag.chunker import (
    load_event_data,
    create_chunks
)

from rag.embedder import (
    Embedder
)

from rag.faiss_store import (
    FAISSStore,
    save_chunks
)

import os


DATA_PATH = "data/event_templates.json"

INDEX_PATH = "event_index.faiss"

CHUNK_PATH = "event_chunks.pkl"


print(
    "\nLoading Event Data..."
)

data = load_event_data(
    DATA_PATH
)

print(
    "Creating Chunks..."
)

chunks = create_chunks(
    data
)

print(
    f"Total Chunks: {len(chunks)}"
)

embedder = Embedder()

print(
    "Generating Embeddings..."
)

embeddings = embedder.encode(
    chunks
)

dimension = len(
    embeddings[0]
)

faiss_store = FAISSStore(
    dimension
)

faiss_store.add_embeddings(
    embeddings
)

print(
    "Saving FAISS Index..."
)

faiss_store.save(
    INDEX_PATH
)

save_chunks(
    chunks,
    CHUNK_PATH
)

print(
    "\nVector Database Created Successfully!"
)

print(
    f"Index File: {INDEX_PATH}"
)

print(
    f"Chunk File: {CHUNK_PATH}"
)