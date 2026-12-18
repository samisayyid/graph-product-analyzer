# Graph Visualization Module

import re
import networkx as nx
import matplotlib.pyplot as plt

from graph_generator import create_graph
from graph_products import create_product


def format_vertex_label(vertex):
    """Format vertex labels with mathematical subscripts."""

    parts = vertex if isinstance(vertex, tuple) else (vertex,)
    math_parts = []

    for part in parts:

        match = re.fullmatch(r"([A-Za-z]+)_([0-9]+)", str(part))

        if match is None:
            # Keep unfamiliar vertex names as ordinary text.
            if isinstance(vertex, tuple):
                return "(" + ", ".join(map(str, vertex)) + ")"
            return str(vertex)

        symbol, index = match.groups()
        math_parts.append(f"{symbol}_{{{index}}}")

    if isinstance(vertex, tuple):
        return "$(" + ", ".join(math_parts) + ")$"

    return "$" + math_parts[0] + "$"


def draw_graph(graph, title="Graph", positions=None,
               highlighted_nodes=None, highlighted_edges=None):

    if positions is None:
        positions = nx.spring_layout(graph, seed=42)

    if highlighted_nodes is None:
        highlighted_nodes = []

    if highlighted_edges is None:
        highlighted_edges = []

    colors = []
    labels = {}

    for vertex in graph.nodes():

        if vertex in highlighted_nodes:
            colors.append("orange")
        else:
            colors.append("skyblue")

        labels[vertex] = format_vertex_label(vertex)

    fig, ax = plt.subplots(figsize=(9, 6))

    nx.draw_networkx(
        graph,
        pos=positions,
        labels=labels,
        node_color=colors,
        node_size=1800,
        edge_color="#404040",
        width=1.8,
        font_size=10,
        ax=ax
    )

    # Highlight selected edges

    if highlighted_edges:
        nx.draw_networkx_edges(
            graph,
            pos=positions,
            edgelist=highlighted_edges,
            edge_color="crimson",
            width=3,
            ax=ax
        )

    ax.set_title(title, fontsize=15)
    ax.set_axis_off()

    fig.tight_layout()

    return fig


def draw_product(G, H, P, title="Graph Product",
                 highlighted_nodes=None, highlighted_edges=None):

    positions = {}

    for i, v in enumerate(G.nodes()):
        for j, u in enumerate(H.nodes()):
            positions[(v, u)] = (j, -i)

    return draw_graph(
        P, title, positions,
        highlighted_nodes, highlighted_edges
    )


# Test visualization

if __name__ == "__main__":

    G = create_graph("path", 3, "v")
    H = create_graph("path", 4, "u")

    P = create_product(G, H, "strong")

    draw_product(G, H, P, "Strong Product", nx.center(P))

    plt.show()