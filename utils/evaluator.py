import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from utils.ground_truth import GROUND_TRUTH

# Find Relevant Chunks
def get_relevant_chunks(query, chunks):

    keywords = GROUND_TRUTH.get(query, [])

    relevant_indices = []

    for idx, chunk in enumerate(chunks):

        chunk_lower = chunk.lower()

        for keyword in keywords:

            if keyword.lower() in chunk_lower:
                relevant_indices.append(idx)
                break

    return relevant_indices

# Retrieval Evaluation
def evaluate_retrieval(
    query,
    query_embedding,
    chunk_embeddings,
    chunks,
    top_k=3
):

    # If no chunks are fetched
    if len(chunk_embeddings) == 0:
        return {
            "precision": 0,
            "recall": 0,
            "hit_rate": 0,
            "mrr": 0
        }

    # Similarity Calculation
    similarities = cosine_similarity(
        [query_embedding],
        chunk_embeddings
    )[0]

    ranked_indices = np.argsort(similarities)[::-1]

    top_k = min(top_k, len(ranked_indices))

    retrieved = ranked_indices[:top_k]

    # Ground Truth Relevant Chunks
    relevant = get_relevant_chunks(query, chunks)

    if not relevant:
        return {
            "precision": 0,
            "recall": 0,
            "hit_rate": 0,
            "mrr": 0
        }

    # Precision & Recall
    retrieved_relevant = len(
        set(retrieved) & set(relevant)
    )

    precision = retrieved_relevant / top_k

    recall = retrieved_relevant / len(relevant)

    hit_rate = 1 if retrieved_relevant > 0 else 0

    # MRR
    reciprocal_rank = 0

    for rank, idx in enumerate(retrieved, start=1):

        if idx in relevant:
            reciprocal_rank = 1 / rank
            break

    return {
        "precision": round(float(precision), 4),
        "recall": round(float(recall), 4),
        "hit_rate": round(float(hit_rate), 4),
        "mrr": round(float(reciprocal_rank), 4)
    }    
    
# Semantic Coherence
def semantic_coherence(chunk_embeddings):

    # Need at least 2 chunks
    if len(chunk_embeddings) < 2:
        return 0

    similarities = []

    for i in range(len(chunk_embeddings) - 1):

        sim = cosine_similarity(
            [chunk_embeddings[i]],
            [chunk_embeddings[i + 1]]
        )[0][0]

        similarities.append(sim)

    return round(float(np.mean(similarities)), 4)


# Average Chunk Size
def average_chunk_size(chunks):

    if not chunks:
        return 0

    sizes = [
        len(chunk.split())
        for chunk in chunks
    ]

    return round(float(np.mean(sizes)), 2)


# Redundancy Score
def redundancy_score(chunks):

    if not chunks:
        return 0

    unique_chunks = set(chunks)

    redundancy = 1 - (
        len(unique_chunks) / len(chunks)
    )
    
    return round(float(redundancy), 4)