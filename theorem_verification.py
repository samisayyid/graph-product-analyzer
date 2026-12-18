# Mathematical Theorem Verification Module
import networkx as nx
from graph_analysis import analyze_graph
from graph_algorithms import calculate_triameter, calculate_cliques
from graph_generator import create_graph
from graph_products import create_product


def verify_product(G, H, product_type="strong"):

    P = create_product(G, H, product_type)

    n_G = G.number_of_nodes()
    m_G = G.number_of_edges()

    n_H = H.number_of_nodes()
    m_H = H.number_of_edges()

    # Theoretical order

    theoretical_order = n_G * n_H

    # Theoretical size

    if product_type == "cartesian":
        theoretical_size = n_G * m_H + n_H * m_G

    elif product_type == "direct":
        theoretical_size = 2 * m_G * m_H

    else:
        theoretical_size = n_G * m_H + n_H * m_G + 2 * m_G * m_H

    # Computational results

    actual_order = P.number_of_nodes()
    actual_size = P.number_of_edges()

    results = {
        "Theoretical Order": theoretical_order,
        "Computational Order": actual_order,
        "Order Verified": theoretical_order == actual_order,
        "Theoretical Size": theoretical_size,
        "Computational Size": actual_size,
        "Size Verified": theoretical_size == actual_size
    }

    # Verify vertex degrees

    degrees_verified = True

    for v, u in P.nodes():

        d_G = G.degree(v)
        d_H = H.degree(u)

        if product_type == "cartesian":
            theoretical_degree = d_G + d_H

        elif product_type == "direct":
            theoretical_degree = d_G * d_H

        else:
            theoretical_degree = d_G + d_H + d_G * d_H

        actual_degree = P.degree((v, u))

        if theoretical_degree != actual_degree:
            degrees_verified = False

    results["Vertex Degrees Verified"] = degrees_verified

    # Advanced strong product theorems

    if product_type == "strong":

        # Clique number verification

        omega_G = calculate_cliques(G)["Clique Number"]
        omega_H = calculate_cliques(H)["Clique Number"]
        omega_P = calculate_cliques(P)["Clique Number"]

        results["Clique Number Verified"] = omega_P == omega_G * omega_H

        # Metric properties require connected factor graphs

        if nx.is_connected(G) and nx.is_connected(H):

            data_G = analyze_graph(G)
            data_H = analyze_graph(H)
            data_P = analyze_graph(P)

            # Eccentricity verification

            eccentricities_verified = True

            for v, u in P.nodes():

                theoretical_ecc = max(
                    data_G["Eccentricities"][v],
                    data_H["Eccentricities"][u]
                )

                actual_ecc = data_P["Eccentricities"][(v, u)]

                if theoretical_ecc != actual_ecc:
                    eccentricities_verified = False

            results["Eccentricities Verified"] = eccentricities_verified

            # Radius verification

            theoretical_radius = max(
                data_G["Radius"], data_H["Radius"]
            )

            results["Radius Verified"] = (
                theoretical_radius == data_P["Radius"]
            )

            # Diameter verification

            D_G = data_G["Diameter"]
            D_H = data_H["Diameter"]

            results["Diameter Verified"] = (
                max(D_G, D_H) == data_P["Diameter"]
            )

            # Triameter verification

            tr_G, _ = calculate_triameter(G)
            tr_H, _ = calculate_triameter(H)
            tr_P, _ = calculate_triameter(P)

            theoretical_triameter = max(
                tr_G, tr_H,
                2 * D_G + D_H,
                D_G + 2 * D_H
            )

            results["Triameter Verified"] = (
                theoretical_triameter == tr_P
            )

        else:
            results["Metric Verification"] = None

    return results


# Test theorem verification

if __name__ == "__main__":

    G = create_graph("path", 3, "v")
    H = create_graph("path", 4, "u")

    for product_type in ["cartesian", "direct", "strong"]:

        print("\nProduct:", product_type)

        results = verify_product(G, H, product_type)

        for name, value in results.items():
            print(name, ":", value)