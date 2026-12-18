# Automated Tests for Graph Product Analyzer

import unittest

from graph_generator import create_graph, create_custom_graph, create_random_graph
from graph_products import create_product
from graph_analysis import analyze_graph
from graph_algorithms import calculate_triameter, calculate_cliques
from theorem_verification import verify_product


class TestGraphProductAnalyzer(unittest.TestCase):

    def setUp(self):

        self.G = create_graph("path", 3, "v")
        self.H = create_graph("path", 4, "u")

    def test_cartesian_product(self):

        P = create_product(self.G, self.H, "cartesian")

        self.assertEqual(P.number_of_nodes(), 12)
        self.assertEqual(P.number_of_edges(), 17)

    def test_direct_product(self):

        P = create_product(self.G, self.H, "direct")

        results = analyze_graph(P)

        self.assertEqual(results["Order"], 12)
        self.assertEqual(results["Size"], 12)
        self.assertFalse(results["Connected"])
        self.assertEqual(results["Connected Components"], 2)
        self.assertIsNone(results["Radius"])

    def test_strong_product(self):

        P = create_product(self.G, self.H, "strong")

        results = analyze_graph(P)

        self.assertEqual(results["Order"], 12)
        self.assertEqual(results["Size"], 29)
        self.assertEqual(results["Minimum Degree"], 3)
        self.assertEqual(results["Maximum Degree"], 8)
        self.assertEqual(results["Radius"], 2)
        self.assertEqual(results["Diameter"], 3)
        self.assertEqual(results["Number of Central Vertices"], 6)

    def test_triameter(self):

        P = create_product(self.G, self.H, "strong")

        triameter, triple = calculate_triameter(P)

        self.assertEqual(triameter, 8)

    def test_clique_number(self):

        P = create_product(self.G, self.H, "strong")

        results = calculate_cliques(P)

        self.assertEqual(results["Clique Number"], 4)
        self.assertEqual(results["Number of Maximal Cliques"], 6)

    def test_different_graph_families(self):

        for graph_type_G in ["path", "cycle", "complete"]:

            for graph_type_H in ["path", "cycle", "complete"]:

                G = create_graph(graph_type_G, 3, "v")
                H = create_graph(graph_type_H, 4, "u")

                for product in ["cartesian", "direct", "strong"]:

                    results = verify_product(G, H, product)

                    for name, value in results.items():

                        if name.endswith("Verified"):
                            self.assertTrue(value)


    def test_custom_graph(self):

        G = create_custom_graph(4, [], prefix="v")

        G.add_edges_from([
            ("v_1", "v_2"),
            ("v_1", "v_3"),
            ("v_1", "v_4")
        ])

        H = create_graph("path", 3, "u")

        expected_sizes = {
            "cartesian": 17,
            "direct": 12,
            "strong": 29
        }

        for product_type, size in expected_sizes.items():

            with self.subTest(product=product_type):

                P = create_product(G, H, product_type)

                self.assertEqual(P.number_of_nodes(), 12)
                self.assertEqual(P.number_of_edges(), size)


    def test_random_graph(self):

        G = create_random_graph(
            5, 0.4, seed=42, prefix="v"
        )

        H = create_graph("path", 3, "u")

        P = create_product(G, H, "strong")

        self.assertEqual(G.number_of_nodes(), 5)
        self.assertEqual(G.number_of_edges(), 5)

        self.assertEqual(P.number_of_nodes(), 15)
        self.assertEqual(P.number_of_edges(), 45)


    def test_disconnected_graph(self):

        G = create_random_graph(
            5, 0.4, seed=42, prefix="v"
        )

        H = create_graph("path", 3, "u")

        P = create_product(G, H, "strong")

        results = analyze_graph(P)

        self.assertFalse(results["Connected"])
        self.assertEqual(results["Connected Components"], 2)

        self.assertIsNone(results["Radius"])
        self.assertIsNone(results["Diameter"])

        triameter, triple = calculate_triameter(P)

        self.assertIsNone(triameter)
        self.assertIsNone(triple)

        cliques = calculate_cliques(P)

        self.assertEqual(cliques["Clique Number"], 6)
if __name__ == "__main__":
    unittest.main(verbosity=2)