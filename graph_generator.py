# Graph Generator Module

import networkx as nx


# Standard graph families

def create_graph(graph_type, n, prefix="v"):

    if n < 1:
        raise ValueError("Number of vertices must be positive")

    vertices = []

    for i in range(1, n + 1):
        vertices.append(prefix + "_" + str(i))

    if graph_type == "path":
        return nx.path_graph(vertices)

    elif graph_type == "cycle":
        if n < 3:
            raise ValueError("Cycle requires at least 3 vertices")
        return nx.cycle_graph(vertices)

    elif graph_type == "complete":
        return nx.complete_graph(vertices)

    else:
        raise ValueError("Invalid graph type")


# Custom graph generator

def create_custom_graph(n, edges, prefix="v"):

    if n < 1:
        raise ValueError("Number of vertices must be positive")

    graph = nx.Graph()

    vertices = [
        prefix + "_" + str(i)
        for i in range(1, n + 1)
    ]

    graph.add_nodes_from(vertices)

    for x, y in edges:

        if x not in vertices or y not in vertices:
            raise ValueError("Invalid vertex")

        if x == y:
            raise ValueError("Self-loops are not allowed")

        graph.add_edge(x, y)

    return graph


# Random graph generator

def create_random_graph(n, probability, seed=42, prefix="v"):

    if n < 1:
        raise ValueError("Number of vertices must be positive")

    if not 0 <= probability <= 1:
        raise ValueError("Probability must be between 0 and 1")

    graph = nx.gnp_random_graph(n, probability, seed=seed)

    mapping = {
        i: prefix + "_" + str(i + 1)
        for i in range(n)
    }

    return nx.relabel_nodes(graph, mapping)


# Test both new generators

if __name__ == "__main__":

    G = create_custom_graph(
        5,
        [("v_1", "v_2"),
         ("v_2", "v_3"),
         ("v_1", "v_3"),
         ("v_3", "v_4")],
        "v"
    )

    print("CUSTOM GRAPH")
    print("Vertices:", list(G.nodes()))
    print("Edges:", list(G.edges()))
    print("Order:", G.number_of_nodes())
    print("Size:", G.number_of_edges())
    print("Connected:", nx.is_connected(G))

    H = create_random_graph(5, 0.4, 42, "u")

    print("\nRANDOM GRAPH")
    print("Vertices:", list(H.nodes()))
    print("Edges:", list(H.edges()))
    print("Order:", H.number_of_nodes())
    print("Size:", H.number_of_edges())