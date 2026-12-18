
# Graph Product Analyzer
# Developed by Sami Ullah

import networkx as nx
import matplotlib.pyplot as plt

print("Welcome to Graph Product Analyzer!")


# Construct a path graph
G = nx.path_graph(["v_1", "v_2", "v_3"])

# Display graph information
print("Vertices:", list(G.nodes()))
print("Edges:", list(G.edges()))

# Calculate order and size
print("Order:", G.number_of_nodes())
print("Size:", G.number_of_edges())


# Define vertex positions
pos = {"v_1": (0, 0), "v_2": (1, 0), "v_3": (2, 0)}

# Draw the graph
nx.draw(G, pos, with_labels=True,
        node_color="skyblue", node_size=1500)

# Add a title
plt.title("Path Graph P3")

# Display the graph
plt.show()



# Construct the second factor graph H
H = nx.path_graph(["u_1", "u_2", "u_3", "u_4"])

# Display graph information
print("Vertices of H:", list(H.nodes()))
print("Edges of H:", list(H.edges()))
print("Order of H:", H.number_of_nodes())
print("Size of H:", H.number_of_edges())

# Define vertex positions
pos_H = {"u_1": (0, 0), "u_2": (1, 0),
         "u_3": (2, 0), "u_4": (3, 0)}

# Draw the second graph
plt.figure()

nx.draw(H, pos_H, with_labels=True,
        node_color="lightgreen", node_size=1500)

plt.title("Path Graph P4")
plt.show()


# Construct the strong product
P = nx.strong_product(G, H)

# Display product information
print("Vertices of Strong Product:", list(P.nodes()))
print("Edges of Strong Product:", list(P.edges()))

# Calculate order and size
print("Order of Strong Product:", P.number_of_nodes())
print("Size of Strong Product:", P.number_of_edges())


# Define positions of product vertices
pos_P = {}

for v, u in P.nodes():
    pos_P[(v, u)] = (pos_H[u][0], -pos[v][0])

# Create a new figure
plt.figure(figsize=(9, 6))

# Draw the strong product
nx.draw(P, pos_P, with_labels=True,
        node_color="lightyellow",
        node_size=2200, font_size=9)

plt.title("Strong Product of P3 and P4")
plt.show()

# Theoretical verification of order and size

n_G = G.number_of_nodes()
m_G = G.number_of_edges()

n_H = H.number_of_nodes()
m_H = H.number_of_edges()

# Mathematical formulas
theoretical_order = n_G * n_H
theoretical_size = n_G * m_H + n_H * m_G + 2 * m_G * m_H

# Computational results
actual_order = P.number_of_nodes()
actual_size = P.number_of_edges()

# Compare the results
print("\nTHEORETICAL VERIFICATION")

print("Theoretical Order:", theoretical_order)
print("Computational Order:", actual_order)
print("Order Verified:", theoretical_order == actual_order)

print("Theoretical Size:", theoretical_size)
print("Computational Size:", actual_size)
print("Size Verified:", theoretical_size == actual_size)

# Vertex degree verification

print("\nVERTEX DEGREE ANALYSIS")

degrees = []

for v, u in P.nodes():

    degree_G = G.degree(v)
    degree_H = H.degree(u)

    theoretical_degree = degree_G + degree_H + degree_G * degree_H

    actual_degree = P.degree((v, u))

    degrees.append(actual_degree)

    print((v, u),
          "Theoretical:", theoretical_degree,
          "Computational:", actual_degree,
          "Verified:", theoretical_degree == actual_degree)

# Minimum and maximum degree

print("Minimum Degree:", min(degrees))
print("Maximum Degree:", max(degrees))

# Degree sequence

print("\nDEGREE SEQUENCE")

degree_sequence = sorted(degrees, reverse=True)

print("Degree Sequence:", degree_sequence)


# Handshaking lemma

print("\nHANDSHAKING LEMMA")

sum_of_degrees = sum(degrees)
twice_edges = 2 * P.number_of_edges()

print("Sum of Degrees:", sum_of_degrees)
print("Twice the Number of Edges:", twice_edges)
print("Handshaking Lemma Verified:",
      sum_of_degrees == twice_edges)


# Graph regularity

print("\nGRAPH REGULARITY")

is_regular = min(degrees) == max(degrees)

print("Is the Graph Regular?", is_regular)

# Graph connectivity

print("\nGRAPH CONNECTIVITY")

connected_G = nx.is_connected(G)
connected_H = nx.is_connected(H)
connected_P = nx.is_connected(P)

print("Is G Connected?", connected_G)
print("Is H Connected?", connected_H)
print("Is Strong Product Connected?", connected_P)


# Theoretical verification

theoretical_connectivity = connected_G and connected_H

print("Connectivity Verified:",
      theoretical_connectivity == connected_P)


# Number of connected components

print("\nCONNECTED COMPONENTS")

components_G = nx.number_connected_components(G)
components_H = nx.number_connected_components(H)
components_P = nx.number_connected_components(P)

print("Components of G:", components_G)
print("Components of H:", components_H)
print("Components of Strong Product:", components_P)

theoretical_components = components_G * components_H

print("Components Verified:",
      theoretical_components == components_P)

# Distance and shortest path

print("\nDISTANCE AND SHORTEST PATH")

# Select two product vertices

source = ("v_1", "u_1")
target = ("v_3", "u_4")

print("Source Vertex:", source)
print("Target Vertex:", target)

# Distances in factor graphs

distance_G = nx.shortest_path_length(G, "v_1", "v_3")
distance_H = nx.shortest_path_length(H, "u_1", "u_4")

print("Distance in G:", distance_G)
print("Distance in H:", distance_H)

# Theoretical and computational distance

theoretical_distance = max(distance_G, distance_H)

actual_distance = nx.shortest_path_length(P, source, target)

print("Theoretical Distance:", theoretical_distance)
print("Computational Distance:", actual_distance)

print("Distance Verified:",
      theoretical_distance == actual_distance)

# Find the shortest path

shortest_path = nx.shortest_path(P, source, target)

print("Shortest Path:", shortest_path)

# Eccentricity of vertices

print("\nECCENTRICITY ANALYSIS")

ecc_G = nx.eccentricity(G)
ecc_H = nx.eccentricity(H)
ecc_P = nx.eccentricity(P)

for v, u in P.nodes():

    theoretical_ecc = max(ecc_G[v], ecc_H[u])
    actual_ecc = ecc_P[(v, u)]

    print((v, u),
          "Theoretical:", theoretical_ecc,
          "Computational:", actual_ecc,
          "Verified:", theoretical_ecc == actual_ecc)


# Radius

print("\nRADIUS")

theoretical_radius = max(nx.radius(G), nx.radius(H))
actual_radius = nx.radius(P)

print("Theoretical Radius:", theoretical_radius)
print("Computational Radius:", actual_radius)
print("Radius Verified:",
      theoretical_radius == actual_radius)


# Diameter

print("\nDIAMETER")

theoretical_diameter = max(nx.diameter(G), nx.diameter(H))
actual_diameter = nx.diameter(P)

print("Theoretical Diameter:", theoretical_diameter)
print("Computational Diameter:", actual_diameter)
print("Diameter Verified:",
      theoretical_diameter == actual_diameter)


# Center

print("\nCENTER")

center_P = nx.center(P)

print("Center of G:", nx.center(G))
print("Center of H:", nx.center(H))
print("Center of Strong Product:", center_P)
print("Number of Central Vertices:", len(center_P))

# Triameter algorithm

from itertools import combinations_with_replacement

def calculate_triameter(graph):

    distances = dict(nx.all_pairs_shortest_path_length(graph))

    maximum = -1
    best_triple = None

    for x, y, z in combinations_with_replacement(graph.nodes(), 3):

        total = distances[x][y] + distances[y][z] + distances[x][z]

        if total > maximum:
            maximum = total
            best_triple = (x, y, z)

    return maximum, best_triple


# Calculate triameters

print("\nTRIAMETER ANALYSIS")

tr_G, triple_G = calculate_triameter(G)
tr_H, triple_H = calculate_triameter(H)
tr_P, triple_P = calculate_triameter(P)

print("Triameter of G:", tr_G)
print("Triameter of H:", tr_H)
print("Triameter of Strong Product:", tr_P)

print("Triametral Triple:", triple_P)


# Theoretical verification

D_G = nx.diameter(G)
D_H = nx.diameter(H)

theoretical_triameter = max(tr_G, tr_H,
                           2 * D_G + D_H,
                           D_G + 2 * D_H)

print("Theoretical Triameter:", theoretical_triameter)
print("Computational Triameter:", tr_P)
print("Triameter Verified:",
      theoretical_triameter == tr_P)

# Clique analysis

print("\nCLIQUE ANALYSIS")

# Find all maximal cliques

cliques_G = list(nx.find_cliques(G))
cliques_H = list(nx.find_cliques(H))
cliques_P = list(nx.find_cliques(P))

print("Maximal Cliques of G:", cliques_G)
print("Maximal Cliques of H:", cliques_H)

print("\nMaximal Cliques of Strong Product:")

for clique in cliques_P:
    print(clique)


# Find maximum cliques

maximum_clique_G = max(cliques_G, key=len)
maximum_clique_H = max(cliques_H, key=len)
maximum_clique_P = max(cliques_P, key=len)


# Calculate clique numbers

omega_G = len(maximum_clique_G)
omega_H = len(maximum_clique_H)
omega_P = len(maximum_clique_P)

print("\nCLIQUE NUMBER")

print("Clique Number of G:", omega_G)
print("Clique Number of H:", omega_H)
print("Clique Number of Strong Product:", omega_P)


# Theoretical verification

theoretical_omega = omega_G * omega_H

print("Theoretical Clique Number:", theoretical_omega)
print("Computational Clique Number:", omega_P)
print("Clique Number Verified:", theoretical_omega == omega_P)

print("A Maximum Clique:", maximum_clique_P)
print("Number of Maximal Cliques:", len(cliques_P))