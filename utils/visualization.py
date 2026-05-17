import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Grouped Bar Chart
def plot_grouped_metrics(results_df):

    metrics = [
        "precision",
        "recall",
        "hit_rate",
        "mrr"
    ]

    # Convert wide → long format
    melted_df = results_df.melt(
        id_vars="strategy",
        value_vars=metrics,
        var_name="Metric",
        value_name="Score"
    )

    fig = px.bar(
        melted_df,
        x="strategy",
        y="Score",
        color="Metric",
        barmode="group",
        title="Retrieval Metrics Comparison"
    )

    st.plotly_chart(fig, use_container_width=True)

# 3D Scatter Plot
def plot_3d_scatter(results_df):

    fig = px.scatter_3d(
        results_df,
        x="precision",
        y="recall",
        z="semantic_coherence",
        color="strategy",
        size="num_chunks",
        hover_name="strategy",
        title="3D Chunking Strategy Comparison",
        labels={
            "precision": "Precision",
            "recall": "Recall",
            "semantic_coherence": "Semantic Coherence"
        }
    )

    fig.update_layout(
        height=700
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Radar Chart
def plot_radar_chart(results_df):

    radar_metrics = [
        "precision",
        "recall",
        "hit_rate",
        "mrr",
        "semantic_coherence"
    ]

    fig = go.Figure()

    for _, row in results_df.iterrows():

        fig.add_trace(
            go.Scatterpolar(
                r=[
                    row["precision"],
                    row["recall"],
                    row["hit_rate"],
                    row["mrr"],
                    row["semantic_coherence"]
                ],
                theta=radar_metrics,
                fill='toself',
                name=row["strategy"]
            )
        )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )
        ),
        title="Radar Chart Comparison"
    )

    st.plotly_chart(fig, use_container_width=True)


# Pie Chart
def plot_chunk_pie_chart(results_df):

    fig = px.pie(
        results_df,
        names="strategy",
        values="num_chunks",
        title="Chunk Distribution by Strategy"
    )

    st.plotly_chart(fig, use_container_width=True)