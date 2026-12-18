# Graph Product Calculator Module

import networkx as nx
from graph_generator import create_graph


def create_product(G, H, product_type="strong"):

    if product_type == "strong":
        return nx.strong_product(G, H)

    elif product_type == "cartesian":
        return nx.cartesian_product(G, H)

    elif product_type == "direct":
        return nx.tensor_product(G, H)

    else:
        raise ValueError("Invalid graph product type")


# Test the graph product calculator

if __name__ == "__main__":

    G = create_graph("path", 3, "v")
    H = create_graph("path", 4, "u")

    product_types = ["cartesian", "direct", "strong"]

    for product_type in product_types:

        P = create_product(G, H, product_type)

        print("\nProduct Type:", product_type)
        print("Order:", P.number_of_nodes())
        print("Size:", P.number_of_edges())