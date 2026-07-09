from graph import Graph

# a function to create a graph from a list of triples
def create_graph_from_triples(triples):
    g = Graph()

# its a loop through each triple v1, v2, weight
    for v1, v2, w in triples:

# it will add edge between v1 and v2 with given weight
        g.add_edge(v1, v2, w)

# return the constructed graph
    return g

