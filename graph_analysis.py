# Graph Analysis Module

import networkx as nx
from graph_generator import create_graph
from graph_products import create_product


def analyze_graph(graph):

    degrees = []

    for vertex, degree in graph.degree():
        degrees.append(degree)

    results = {
        "Order": graph.number_of_nodes(),
        "Size": graph.number_of_edges(),
        "Minimum Degree": min(degrees),
        "Maximum Degree": max(degrees),
        "Degree Sequence": sorted(degrees, reverse=True),
        "Average Degree": sum(degrees) / len(degrees),
        "Regular": min(degrees) == max(degrees),
        "Connected": nx.is_connected(graph),
        "Connected Components": nx.number_connected_components(graph),
        "Handshaking Lemma Verified": sum(degrees) == 2 * graph.number_of_edges()
    }

    # Metric properties

    if results["Connected"]:

        eccentricities = nx.eccentricity(graph)

        radius = min(eccentricities.values())
        diameter = max(eccentricities.values())

        center = []

        for vertex in eccentricities:
            if eccentricities[vertex] == radius:
                center.append(vertex)

        results["Eccentricities"] = eccentricities
        results["Radius"] = radius
        results["Diameter"] = diameter
        results["Center"] = center
        results["Number of Central Vertices"] = len(center)

    else:

        results["Eccentricities"] = None
        results["Radius"] = None
        results["Diameter"] = None
        results["Center"] = None
        results["Number of Central Vertices"] = None

    return results


# Test the graph analysis module

if __name__ == "__main__":

    G = create_graph("path", 3, "v")
    H = create_graph("path", 4, "u")

    P = create_product(G, H, "strong")

    results = analyze_graph(P)

    print("\nGRAPH ANALYSIS RESULTS")

    for property_name, value in results.items():
        print(property_name, ":", value)