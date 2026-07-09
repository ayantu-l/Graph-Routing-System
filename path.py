import os
from json_loader import read_graph_from_json

# its a list of JSON files to test
files = [
    "json_files/graph_1.json",
    "json_files/graph_2.json", 
    "json_files/graph_3.json",
    "json_files/graph_4.json",
    "json_files/graph_5.json",
    "json_files/my_graph.json"
]

# loop through each file
for file_name in files:

# check if file exists
    if os.path.exists(file_name):
        try:

# it read graph from file and run dijkstra from vertex A to Z
            graph = read_graph_from_json(file_name)
            path, dist = graph.dijkstra("A", "Z")

# if a path is found
            if path:
                print(f"\nFile: {file_name}")
                print(f"  Distance: {dist}")
                print(f"  Path: {' -> '.join(path)}")
            else:
                print(f"\nFile: {file_name}")
                print(f"  No path found from A to Z")
        except Exception as e:
            print(f"\nFile: {file_name}")
            print(f"  Error: {e}")
    else:
        print(f"\nFile not found: {file_name}")