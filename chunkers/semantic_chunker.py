from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_chunking(text, similarity_threshold=0.65):
    sentences = text.split(".")

    sentences = [s.strip() for s in sentences if s.strip()]

    if len(sentences) <= 1:
        return [text]

    embeddings = model.encode(sentences)

    chunks = []
    current_chunk = sentences[0]

    for i in range(1, len(sentences)):
        sim = cosine_similarity(
            [embeddings[i - 1]],
            [embeddings[i]]
        )[0][0]

        if sim >= similarity_threshold:
            current_chunk += ". " + sentences[i]
        else:
            chunks.append(current_chunk)
            current_chunk = sentences[i]

    chunks.append(current_chunk)

    return chunks