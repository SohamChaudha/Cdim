# Kruskal's Minimum Spanning Tree Algorithm using Class

class Graph:

    # Constructor
    def __init__(self, vertices):
        self.V = vertices
        self.graph = []

    # Function to add an edge
    def add_edge(self, u, v, w):
        self.graph.append([u, v, w])

    # Find function with path compression
    def find(self, parent, i):
        if parent[i] != i:
            parent[i] = self.find(parent, parent[i])
        return parent[i]

    # Union function using rank
    def union(self, parent, rank, x, y):

        root_x = self.find(parent, x)
        root_y = self.find(parent, y)

        # Attach smaller rank tree under bigger rank tree
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y

        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x

        else:
            parent[root_y] = root_x
            rank[root_x] += 1

    # Function to perform Kruskal's Algorithm
    def kruskal_mst(self):

        result = []

        # Step 1: Sort edges according to weight
        self.graph = sorted(self.graph, key=lambda item: item[2])

        parent = []
        rank = []

        # Create disjoint sets
        for node in range(self.V):
            parent.append(node)
            rank.append(0)

        e = 0  # Number of edges in MST
        i = 0  # Index for sorted edges

        # MST will have V-1 edges
        while e < self.V - 1:

            # Pick smallest edge
            u, v, w = self.graph[i]
            i += 1

            x = self.find(parent, u)
            y = self.find(parent, v)

            # Include edge if no cycle is formed
            if x != y:
                e += 1
                result.append([u, v, w])
                self.union(parent, rank, x, y)

        # Print MST
        print("Edges in Minimum Spanning Tree:")

        total_cost = 0

        for u, v, weight in result:
            print(f"{u} -- {v} == {weight}")
            total_cost += weight

        print("Total Cost of MST =", total_cost)


# Driver Code

g = Graph(5)

g.add_edge(0, 1, 2)
g.add_edge(0, 3, 6)
g.add_edge(1, 2, 3)
g.add_edge(1, 3, 8)
g.add_edge(1, 4, 5)
g.add_edge(2, 4, 7)
g.add_edge(3, 4, 9)

g.kruskal_mst()