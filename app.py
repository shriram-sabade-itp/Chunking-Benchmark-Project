import streamlit as st
import pandas as pd

from utils.file_loader import load_document
from utils.preprocessing import preprocess_text
from utils.embeddings import generate_embeddings

from utils.evaluator import (
    evaluate_retrieval,
    semantic_coherence,
    average_chunk_size,
    redundancy_score
)

from utils.visualization import (
    plot_grouped_metrics,
    plot_radar_chart,
    plot_chunk_pie_chart,
    plot_3d_scatter
)

from chunkers.fixed_chunker import fixed_chunking
from chunkers.recursive_chunker import recursive_chunking
from chunkers.semantic_chunker import semantic_chunking
from chunkers.unstructured_chunker import unstructured_chunking

from sentence_transformers import SentenceTransformer

# Embedding Model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


# Streamlit Config
st.set_page_config(
    page_title="Chunking Benchmark Tool",
    layout="wide"
)
st.title("Chunking Benchmark Tool")


# File Upload
uploaded_files = st.file_uploader(
    "Upload documents",
    type=["txt", "pdf", "docx"],
    accept_multiple_files=True
)

# Query Input
query = st.text_input("Enter Retrieval Query")


# Run Benchmark
if st.button("Run Benchmark"):

    # Validation
    if not uploaded_files:
        st.error("Please upload at least one document.")
        st.stop()

    if not query.strip():
        st.error("Please enter a retrieval query.")
        st.stop()

    combined_text = ""

    # Read Uploaded Files
    for file in uploaded_files:

        temp_path = f"temp_{file.name}"

        try:
            with open(temp_path, "wb") as f:
                f.write(file.read())

            text = load_document(temp_path)

            if text:
                combined_text += text + "\n"

        except Exception as e:
            st.warning(f"Error reading {file.name}: {e}")

    # Preprocessing
    combined_text = preprocess_text(combined_text)

    if not combined_text.strip():
        st.error("No readable text found.")
        st.stop()

    # Chunking Strategies
    strategies = {
        "Fixed": fixed_chunking,
        "Recursive": recursive_chunking,
        "Semantic": semantic_chunking,
        "Unstructured": unstructured_chunking
    }
    results = []

    # Query Embedding
    query_embedding = embedding_model.encode(query)

    # Evaluate Each Strategy
    for strategy_name, strategy_function in strategies.items():

        try:
            # Generate Chunks
            chunks = strategy_function(combined_text)

            if not chunks:
                st.warning(f"{strategy_name} generated no chunks.")
                continue

            # Generate Chunk Embeddings
            chunk_embeddings = generate_embeddings(chunks)

            # Retrieval Evaluation
            retrieval_metrics = evaluate_retrieval(
                query=query,
                query_embedding=query_embedding,
                chunk_embeddings=chunk_embeddings,
                chunks=chunks
            )

            # Collect Metrics
            result = {
                "strategy": strategy_name,
                "precision": retrieval_metrics["precision"],
                "recall": retrieval_metrics["recall"],
                "hit_rate": retrieval_metrics["hit_rate"],
                "mrr": retrieval_metrics["mrr"],
                "semantic_coherence": semantic_coherence(chunk_embeddings),
                "avg_chunk_size": average_chunk_size(chunks),
                "num_chunks": len(chunks)
            }

            results.append(result)

            st.success(f"{strategy_name} completed successfully.")

        except Exception as e:
            st.error(f"Error in {strategy_name}: {e}")

    # ---------------------------------------------
    # Display Results
    # ---------------------------------------------

    if not results:
        st.error("No successful chunking results.")
        st.stop()

    results_df = pd.DataFrame(results)
    st.subheader("Benchmark Results")
    st.dataframe(
        results_df,
        use_container_width=True
    )

    # Visualizations
    st.subheader("Visualizations")

    # First Row
    col1, col2 = st.columns(2)
    with col1:
        plot_grouped_metrics(results_df)

    with col2:
        plot_radar_chart(results_df)

    # Second Row
    col3, col4 = st.columns([1, 1])

    with col3:
        plot_chunk_pie_chart(results_df)

    with col4:  
        plot_3d_scatter(results_df)