# Graph Product Analyzer

Developed by Sami Ullah

## Overview

Graph Product Analyzer is a Python-based interactive application
for computational graph theory, graph product visualization,
mathematical analysis, and computational theorem verification.

The project is inspired by my Master's thesis, "Strong Product
of Graphs", and my research interests in discrete mathematics,
graph theory, combinatorics, and graph algorithms.

## Supported Graph Types

- Path graphs
- Cycle graphs
- Complete graphs
- Custom graphs
- Random graphs

Custom graphs allow users to construct simple undirected graphs
by selecting their vertices and edges, including disconnected
graphs and graphs with isolated vertices.

Random graphs are generated using the Erdős–Rényi G(n, p)
model with an adjustable edge probability and random seed.

## Supported Graph Products

- Cartesian Product
- Direct Product (Tensor Product)
- Strong Product

## Main Features

### Structural Properties

- Order and size
- Minimum and maximum degree
- Degree sequence
- Average degree
- Regularity
- Connectivity
- Connected components
- Handshaking lemma verification

### Metric Properties

- Eccentricity
- Radius
- Diameter
- Graph center
- Central vertices
- Shortest paths

### Graph Algorithms

- Triameter
- Triametral triple
- Clique number
- Maximum clique
- Maximal cliques

### Computational Theorem Verification

The application compares computational results with applicable
theoretical formulas for graph products, including:

- Order
- Size
- Vertex degrees
- Clique number
- Eccentricity
- Radius
- Diameter
- Triameter

Computational verification does not replace mathematical proof.

### Interactive Visualization

- Visualization of factor graphs
- Visualization of graph products
- Highlighting central vertices
- Highlighting maximum cliques
- Highlighting triametral triples
- Shortest path visualization

### Export Research Results

Users can download:

- Graph visualization in PNG format
- Mathematical analysis in CSV format
- Edge list in CSV format

The analysis report also records factor graph vertices,
edges, random seed, and edge probability where applicable.

## Technologies Used

- Python
- NetworkX
- Matplotlib
- Streamlit
- Python unittest

## Project Structure

```text
Graph_Product_Analyzer/
│
├── app.py
├── main.py
├── graph_generator.py
├── graph_products.py
├── graph_analysis.py
├── graph_algorithms.py
├── graph_visualization.py
├── theorem_verification.py
├── test_graph_products.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

## Installation

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Execute the following command in the project directory:

```bash
python -m streamlit run app.py
```

The application can then be accessed locally at:

http://localhost:8501

## Example

Select a custom graph G with four vertices and edges:

- v_1 -- v_2
- v_1 -- v_3
- v_1 -- v_4

Select a path graph H with three vertices.

Choose the Strong Product.

Expected results:

| Property | Value |
|---|---:|
| Order | 12 |
| Size | 29 |
| Maximum Degree | 11 |
| Radius | 1 |
| Diameter | 2 |
| Clique Number | 4 |
| Connected Components | 1 |

## Automated Testing

Run the automated tests using:

```bash
python -m unittest test_graph_products -v
```

The test suite includes nine test methods with additional
subtests covering graph products, graph algorithms,
theorem verification, custom graphs, random graphs,
and disconnected graphs.

All tests passed during local development.

## Current Limitations

- The interface currently supports up to six vertices
  per factor graph.
- Only simple undirected graphs are supported.
- Exact triameter and clique algorithms may be
  computationally expensive for larger graphs.
- Whole-graph metric properties are reported as
  unavailable for disconnected graphs.
- Computational experiments do not constitute
  mathematical proofs.

## Future Development

- Support for larger graphs
- Additional graph families and graph products
- Advanced graph algorithms
- Additional graph layout options
- Experimental comparison of graph invariants
- Improved computational performance

## Developer

Sami Ullah

Research interests:

- Graph Theory
- Discrete Mathematics
- Combinatorics
- Graph Products
- Graph Algorithms
- Computational Mathematics

The software was implemented and tested as a personal learning and computational graph theory project with AI-assisted programming guidance.