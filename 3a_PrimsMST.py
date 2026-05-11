class Graph:

    # Constructor to initialize graph
    def __init__(self, vertices):

        # Store total number of vertices
        self.V = vertices

        # Create adjacency matrix filled with 0
        # graph[i][j] represents weight between vertex i and j
        self.graph = [[0 for column in range(vertices)]
                      for row in range(vertices)]

    # Function to find vertex with minimum key value
    def min_key(self, key, mst_set):

        # Initialize minimum value with infinity
        minimum = float('inf')

        # Traverse all vertices
        for v in range(self.V):

            # Select smallest unvisited vertex
            if key[v] < minimum and mst_set[v] == False:

                # Update minimum value
                minimum = key[v]

                # Store index of minimum vertex
                min_index = v

        # Return vertex having minimum key value
        return min_index

    # Function to implement Prim's Algorithm
    def prim_mst(self):

        # key[] stores minimum edge weight needed
        # to connect a vertex to MST
        key = [float('inf')] * self.V

        # parent[] stores MST structure
        # parent[i] = vertex connected to i
        parent = [None] * self.V

        # First vertex key value is 0
        # So algorithm starts from vertex 0
        key[0] = 0

        # mst_set[] keeps track of visited vertices
        mst_set = [False] * self.V

        # First vertex is root node
        # Root has no parent
        parent[0] = -1

        # Loop runs for all vertices
        for count in range(self.V):

            # Pick minimum key vertex
            # not already included in MST
            u = self.min_key(key, mst_set)

            # Include selected vertex in MST
            mst_set[u] = True

            # Traverse all adjacent vertices
            for v in range(self.V):

                # Conditions:
                # 1. Edge exists between u and v
                # 2. Vertex v not already included in MST
                # 3. Edge weight is smaller than current key value

                if (self.graph[u][v] > 0 and
                    mst_set[v] == False and
                    key[v] > self.graph[u][v]):

                    # Update minimum edge weight
                    key[v] = self.graph[u][v]

                    # Store parent vertex
                    parent[v] = u

        # Print Minimum Spanning Tree
        print("Edge \tWeight")

        # Traverse vertices from 1
        # because vertex 0 is root
        for i in range(1, self.V):

            # Print edge and weight
            print(parent[i], "-", i, "\t",
                  self.graph[i][parent[i]])


# ---------------- Main Program ----------------

# Create graph object with 5 vertices
g = Graph(5)

# Adjacency Matrix Representation
#
# graph[i][j] = weight between i and j
#
# Example:
# graph[0][1] = 2
# means edge between 0 and 1 has weight 2

g.graph = [

    #0  1  2  3  4
    [0, 2, 0, 6, 0],  # Connections of vertex 0
    [2, 0, 3, 8, 5],  # Connections of vertex 1
    [0, 3, 0, 0, 7],  # Connections of vertex 2
    [6, 8, 0, 0, 9],  # Connections of vertex 3
    [0, 5, 7, 9, 0]   # Connections of vertex 4
]

# Visual Representation of Graph
#
#         2
#     0 ------- 1
#     |         | \
#    6|         |5 \3
#     |         |   \
#     3 ------- 4 ---2
#          9       7

# Call Prim's Algorithm
g.prim_mst()