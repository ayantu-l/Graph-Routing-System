# Dijkstra Shortest Path

Python implementation of a weighted graph and Dijkstra's shortest path algorithm.

## Features

- Edge and Graph classes
- Weighted undirected graph representation
- Graph creation from lists of triples
- JSON graph loading
- Dijkstra's shortest path algorithm
- Validation for invalid graph structures
- Shortest path calculation from A to Z

## Requirements

- Python 3.10 or later
- No external libraries are required.

## Project Structure

graph.py

- Contains the Edge and Graph classes and the implementation of Dijkstra's algorithm.

graph_builder.py

- Creates Graph objects from lists of triples.

json_loader.py

- Reads graph data from JSON files and converts it into Graph objects.

paths.py

- Runs Dijkstra's algorithm on the provided graph files.

## JSON Format

- Graphs are stored as JSON files containing a list of triples:

[
["A", "B", 4],
["A", "C", 2],
["B", "C", 1]
]

Each triple represents:

* Vertex 1
* Vertex 2
* Edge distance

## Running the Program

- Run the following command:
*  python paths.py

The program will:

1. Load graph data from JSON file.
2. Find the shortest path from A to Z.
3. Display the shortest path and total distance.

## Exceptions Raised

The program raises exceptions in the following situations:

1. Edge with identical endpoints

Example: ("A", "A", 5)
Reason: A road from a city to itself is not allowed.

2. Duplicate edge

Example from graph_2.json:

("A", "B", 1)

("B", "A", 1)

Reason: The graph is undirected, therefore these two edges represent the same connection. Only one edge may exist between a pair of vertices.

## Example Results

### graph_1.json

Distance: 4.0
Path: A -> B -> C -> Z

### graph_2.json

Result: error duplicate edge is not allowed.

### graph_3.json

Result: No path found from A to Z.

### graph_4.json

Distance: 18.0
Path: A -> B -> E -> I -> F -> G -> L -> R -> P -> T -> V -> X -> Y -> Z

### graph_5.json

Result: No path found from A to Z.

### my_graph.json

Distance: 13.0
Path:A -> C -> E -> G -> Z

## Future Improvements

Future Enhancements
Directed graph support
Graph visualization
Interactive user input
Support for additional file formats such as CSV
Display of alternative shortest paths

