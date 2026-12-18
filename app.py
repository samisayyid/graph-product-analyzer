# Graph Product Analyzer - Web Application

import csv
from io import BytesIO, StringIO
from itertools import combinations

import networkx as nx
import streamlit as st
import matplotlib.pyplot as plt

from graph_generator import (
    create_graph,
    create_custom_graph,
    create_random_graph
)
from graph_products import create_product
from graph_visualization import draw_graph, draw_product
from graph_analysis import analyze_graph
from graph_algorithms import calculate_triameter, calculate_cliques
from theorem_verification import verify_product


st.set_page_config(
    page_title="Graph Product Analyzer",
    layout="wide"
)

st.title("Graph Product Analyzer")
st.caption("Developed by Sami Ullah")


# Sidebar controls

st.sidebar.header("Graph Settings")


def graph_controls(name, prefix, default_n):
    """Select and generate one factor graph."""

    graph_type = st.sidebar.selectbox(
        f"Select Graph {name}",
        ["path", "cycle", "complete", "custom", "random"],
        format_func=str.title,
        key=f"graph_type_{name}"
    )

    n = st.sidebar.slider(
        f"Number of vertices in {name}",
        min_value=3 if graph_type == "cycle" else 1,
        max_value=6,
        value=default_n,
        key=f"order_{name}_{graph_type}"
    )

    settings = {}

    if graph_type == "custom":

        vertices = [
            f"{prefix}_{i}" for i in range(1, n + 1)
        ]

        possible_edges = list(combinations(vertices, 2))

        selected_edges = st.sidebar.multiselect(
            f"Select edges of Graph {name}",
            options=possible_edges,
            format_func=lambda edge: f"{edge[0]} — {edge[1]}",
            key=f"custom_edges_{name}_{n}"
        )

        # Create all vertices first, including isolated vertices.
        # The selected edges are already valid, labeled vertex pairs.
        graph = create_custom_graph(n, [], prefix=prefix)
        graph.add_edges_from(selected_edges)

    elif graph_type == "random":

        probability = st.sidebar.slider(
            f"Edge probability of Graph {name}",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.05,
            key=f"probability_{name}"
        )

        seed = int(st.sidebar.number_input(
            f"Random seed of Graph {name}",
            min_value=0,
            max_value=2147483647,
            value=42,
            step=1,
            key=f"seed_{name}"
        ))

        graph = create_random_graph(
            n,
            probability,
            seed=seed,
            prefix=prefix
        )

        settings["Edge Probability"] = probability
        settings["Random Seed"] = seed

    else:

        graph = create_graph(graph_type, n, prefix)

    return graph_type, n, graph, settings


# Generate factor graphs

graph_type_G, n_G, G, settings_G = graph_controls("G", "v", 3)
graph_type_H, n_H, H, settings_H = graph_controls("H", "u", 4)


# Select graph product

product_type = st.sidebar.selectbox(
    "Select Graph Product",
    ["strong", "cartesian", "direct"],
    format_func=str.title
)

P = create_product(G, H, product_type)


# Calculate mathematical properties

results = analyze_graph(P)
triameter, triple = calculate_triameter(P)
clique_results = calculate_cliques(P)
verification = verify_product(G, H, product_type)


# Display basic properties

col1, col2, col3, col4 = st.columns(4)

col1.metric("Order", P.number_of_nodes())
col2.metric("Size", P.number_of_edges())
col3.metric("Maximum Degree", max(dict(P.degree()).values()))
col4.metric("Components", nx.number_connected_components(P))


# Display factor graphs

with st.expander("View Factor Graphs (G and H)"):

    col_G, col_H = st.columns(2)

    symbols = {
        "path": "P",
        "cycle": "C",
        "complete": "K"
    }

    for column, graph, graph_type, name in [
        (col_G, G, graph_type_G, "G"),
        (col_H, H, graph_type_H, "H")
    ]:

        with column:

            n = graph.number_of_nodes()

            if graph_type in symbols:

                st.latex(
                    name + "=" + symbols[graph_type]
                    + "_{" + str(n) + "}"
                )

            else:

                st.markdown(
                    f"**Graph {name}: {graph_type.title()} Graph**"
                )

            if graph_type == "path":

                positions = {
                    vertex: (i, 0)
                    for i, vertex in enumerate(graph.nodes())
                }

            elif graph_type in ["custom", "random"]:

                positions = nx.spring_layout(graph, seed=42)

            else:

                positions = nx.circular_layout(graph)

            figure = draw_graph(
                graph,
                "Graph " + name,
                positions
            )

            st.pyplot(figure, width=400)
            plt.close(figure)

            st.write("Order:", graph.number_of_nodes())
            st.write("Size:", graph.number_of_edges())
            st.write("Edges:", str(list(graph.edges())))


# Interactive graph highlighting

highlight_option = st.sidebar.selectbox(
    "Visualization Options",
    ["None", "Center", "Maximum Clique",
     "Triametral Triple", "Shortest Path"]
)

highlighted_nodes = []
highlighted_edges = []

if highlight_option == "Center":

    if results["Connected"]:
        highlighted_nodes = results["Center"]
    else:
        st.info("Center is unavailable for disconnected graphs.")

elif highlight_option == "Maximum Clique":

    highlighted_nodes = clique_results["Maximum Clique"]

elif highlight_option == "Triametral Triple":

    if triple is not None:
        highlighted_nodes = list(triple)
    else:
        st.info("No triametral triple is available for this graph.")

elif highlight_option == "Shortest Path":

    vertices = list(P.nodes())

    source = st.sidebar.selectbox(
        "Source Vertex",
        vertices,
        key="shortest_path_source"
    )

    target = st.sidebar.selectbox(
        "Target Vertex",
        vertices,
        index=len(vertices) - 1,
        key="shortest_path_target"
    )

    if nx.has_path(P, source, target):

        path = nx.shortest_path(P, source, target)

        highlighted_nodes = path
        highlighted_edges = list(zip(path[:-1], path[1:]))

        st.sidebar.metric("Shortest Distance", len(path) - 1)
        st.write("Shortest Path:", str(path))

    else:

        st.warning("No path exists between the selected vertices.")


# Display graph product

fig = draw_product(
    G, H, P,
    product_type.title() + " Product",
    highlighted_nodes=highlighted_nodes,
    highlighted_edges=highlighted_edges
)

st.pyplot(fig, width=800)


# Prepare graph visualization for download

image_buffer = BytesIO()

fig.savefig(
    image_buffer,
    format="png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

if highlighted_nodes:
    st.caption("Orange vertices represent: " + highlight_option)


# Prepare mathematical research report

report_buffer = StringIO()
writer = csv.writer(report_buffer)

writer.writerow(["Category", "Property", "Value"])

for name, graph_type, graph, settings in [
    ("G", graph_type_G, G, settings_G),
    ("H", graph_type_H, H, settings_H)
]:

    writer.writerow(["Settings", f"Graph {name}", graph_type])

    writer.writerow([
        "Settings", f"Order of {name}", graph.number_of_nodes()
    ])

    writer.writerow([
        "Settings", f"Vertices of {name}", list(graph.nodes())
    ])

    writer.writerow([
        "Settings", f"Edges of {name}", list(graph.edges())
    ])

    for property_name, value in settings.items():

        writer.writerow([
            "Settings", f"{property_name} of {name}", value
        ])

writer.writerow(["Settings", "Graph Product", product_type])
writer.writerow(["Graph Analysis", "Product Vertices", list(P.nodes())])

for name, value in results.items():
    writer.writerow(["Graph Analysis", name, value])

writer.writerow(["Graph Algorithms", "Triameter", triameter])
writer.writerow(["Graph Algorithms", "Triametral Triple", triple])

for name, value in clique_results.items():
    writer.writerow(["Clique Analysis", name, value])

for name, value in verification.items():
    writer.writerow(["Theorem Verification", name, value])


# Prepare edge list

edge_buffer = StringIO()
edge_writer = csv.writer(edge_buffer)

edge_writer.writerow(["Source Vertex", "Target Vertex"])

for source_vertex, target_vertex in P.edges():
    edge_writer.writerow([source_vertex, target_vertex])


# Download buttons

with st.expander("Download Research Results"):

    download1, download2, download3 = st.columns(3)

    download1.download_button(
        "Download Graph (PNG)",
        data=image_buffer.getvalue(),
        file_name="graph_product.png",
        mime="image/png"
    )

    download2.download_button(
        "Download Analysis (CSV)",
        data=report_buffer.getvalue().encode("utf-8-sig"),
        file_name="graph_analysis.csv",
        mime="text/csv"
    )

    download3.download_button(
        "Download Edge List (CSV)",
        data=edge_buffer.getvalue().encode("utf-8-sig"),
        file_name="graph_edges.csv",
        mime="text/csv"
    )


# Mathematical Analysis Dashboard

st.divider()
st.subheader("Mathematical Analysis")

tab1, tab2, tab3, tab4 = st.tabs([
    "Structural Properties",
    "Metric Properties",
    "Graph Algorithms",
    "Theorem Verification"
])


# Structural properties

with tab1:

    properties = [
        "Order",
        "Size",
        "Minimum Degree",
        "Maximum Degree",
        "Degree Sequence",
        "Average Degree",
        "Regular",
        "Connected",
        "Connected Components",
        "Handshaking Lemma Verified"
    ]

    st.table([
        {"Property": name, "Value": str(results[name])}
        for name in properties
    ])


# Metric properties

with tab2:

    if results["Connected"]:

        st.metric("Radius", results["Radius"])
        st.metric("Diameter", results["Diameter"])

        st.write("Center:", str(results["Center"]))

        st.write(
            "Central Vertices:",
            results["Number of Central Vertices"]
        )

        st.table([
            {"Vertex": str(vertex), "Eccentricity": value}
            for vertex, value in results["Eccentricities"].items()
        ])

    else:

        st.info(
            "Metric properties are unavailable for disconnected graphs."
        )


# Graph algorithms

with tab3:

    st.metric(
        "Triameter",
        triameter if triameter is not None else "N/A"
    )

    st.write("Triametral Triple:", str(triple))

    st.metric("Clique Number", clique_results["Clique Number"])

    st.write(
        "Maximum Clique:",
        str(clique_results["Maximum Clique"])
    )

    st.write(
        "Number of Maximal Cliques:",
        clique_results["Number of Maximal Cliques"]
    )

    with st.expander("View All Maximal Cliques"):

        for clique in clique_results["Maximal Cliques"]:
            st.write(str(clique))


# Theorem verification

with tab4:

    st.table([
        {"Property": name, "Result": str(value)}
        for name, value in verification.items()
    ])

    st.caption("Computational verification for the selected graphs.")
