import json
from graph_builder import create_graph_from_triples

# a function that reads graph data from a JSON file
def read_graph_from_json(filename):

# opens the file in read mode
    with open(filename, 'r') as f:
        data = json.load(f)

# this converts a data into a Graph object and return it
    return create_graph_from_triples(data)  

