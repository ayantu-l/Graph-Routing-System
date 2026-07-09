# used for queue in Dijkstra algorithm
import heapq  

# class to represent an edge in the graph
# v1 = vertex 1 
# v2 = vertex 2 
class Edge:
    def __init__(self, v1, v2, distance=None):
         # store vertices as strings and also convert to strings
        self.v1 = str(v1)
        self.v2 = str(v2)
        if self.v1 == self.v2:
            raise Exception("edge with same endpoints is not allowed.")

        # checkes if distance is valid
        if distance is not None:
            distance = float(distance)
            if distance < 0:
                raise Exception("negative distance is not allowed.")

        self.v1 = v1
        self.v2 = v2
        self.distance = distance

# class to represent the graph
class Graph:
    def __init__(self):
        self.edges = []

# here its a method to add an edge to the graph
    def add_edge(self, v1, v2, distance=None):
        self.v1, self.v2 = str(v1), str(v2)

# its prevent a loop
        if self.v1 == self.v2:
            raise Exception("edge with same endpoints is not allowed.")

        for edge in self.edges:
            if {self.v1, self.v2} == {edge.v1, edge.v2}:
                raise Exception("duplicate edge is not allowed.")

        self.edges.append(Edge(v1, v2, distance))

 # return list of all vertices in the graph
    def list_vertices(self):
        vertices = set()
        for edge in self.edges:
            vertices.add(edge.v1)
            vertices.add(edge.v2)
        return list(vertices)
    
# it checkes if two vertices are connected
    def are_adjacent(self, v1, v2):
        for edge in self.edges:
            if {str(v1), str(v2)} == {edge.v1, edge.v2}:
                return True
        return False

 # gets all neighbouring vertices of a given vertex
    def get_neighbours(self, vertex):
        vertex = str(vertex)

        neighbours = []
        for edge in self.edges:
            if edge.v1 == vertex:
                neighbours.append(edge.v2)
            elif edge.v2 == vertex:
                neighbours.append(edge.v1)
        return neighbours
    
# it gets weight like the distance between two vertices
    def get_weight(self, v1, v2):
        for edge in self.edges:
            if {str(v1), str(v2)} == {edge.v1, edge.v2}:
                return edge.distance
        return float('inf')
    
# dijkstra is algorithm to find shortest path    
    def dijkstra(self, start, end):
        start, end = str(start), str(end)
        vertices = self.list_vertices()

# checks if start and end exist
        if start not in vertices or end not in vertices:
            return None, None

# the initialize distances and previous nodes
        distances = {v: float('inf') for v in vertices}
        previous = {v: None for v in vertices}
        distances[start] = 0
        pq = [(0, start)]

        while pq:
            current_dist, current_v = heapq.heappop(pq)

# it stops if we reached the destination
            if current_v == end:
                break
# it skip outdated queue entries           
            if current_dist > distances[current_v]:
                continue
# it update shorter path
            for neighbour in self.get_neighbours(current_v):
                weight = self.get_weight(current_v, neighbour)
                new_dist = current_dist + weight
           
                if new_dist < distances[neighbour]:
                    distances[neighbour] = new_dist
                    previous[neighbour] = current_v
                    heapq.heappush(pq, (new_dist, neighbour))

# if no path found   
        if distances[end] == float('inf'):
            return None, None

# it will reconstruct shortest path
        path = []
        curr = end
        while curr is not None:
            path.insert(0, curr)
            curr = previous[curr]

# return path and total distance
        return path, distances[end]
  