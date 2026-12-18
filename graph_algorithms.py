# Graph Algorithms Module

import networkx as nx
from itertools import combinations_with_replacement
from graph_generator import create_graph
from graph_products import create_product


# Triameter algorithm

def calculate_triameter(graph):

    if graph.number_of_nodes() == 0 or not nx.is_connected(graph):
        return None, None

    distances = dict(nx.all_pairs_shortest_path_length(graph))

    maximum = -1
    best_triple = None

    for x, y, z in combinations_with_replacement(graph.nodes(), 3):

        total = distances[x][y] + distances[y][z] + distances[x][z]

        if total > maximum:
            maximum = total
            best_triple = (x, y, z)

    return maximum, best_triple


# Clique analysis algorithm

def calculate_cliques(graph):

    maximal_cliques = list(nx.find_cliques(graph))

    maximum_clique = max(maximal_cliques, key=len, default=[])

    results = {
        "Clique Number": len(maximum_clique),
        "Maximum Clique": maximum_clique,
        "Number of Maximal Cliques": len(maximal_cliques),
        "Maximal Cliques": maximal_cliques
    }

    return results


# Test the algorithms

if __name__ == "__main__":

    G = create_graph("path", 3, "v")
    H = create_graph("path", 4, "u")

    P = create_product(G, H, "strong")

    triameter, triple = calculate_triameter(P)

    print("Triameter:", triameter)
    print("Triametral Triple:", triple)

    results = calculate_cliques(P)

    for name, value in results.items():
        print(name, ":", value)