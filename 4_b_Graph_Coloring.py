# Assignment:
# Implement Graph Coloring Problem using
# Constraint Satisfaction Problem (CSP),
# Backtracking and Branch & Bound
# using Graph Class


# Create Graph class
class Graph:

    # Constructor Function
    # Automatically called when object is created
    def __init__(self, vertices, num_colors):

        # Store number of vertices in graph
        self.V = vertices

        # Store total number of colors available
        self.num_colors = num_colors

        # Create adjacency matrix initialized with 0
        #
        # Example for 4 vertices:
        #
        # 0 0 0 0
        # 0 0 0 0
        # 0 0 0 0
        # 0 0 0 0
        #
        # graph[i][j] = 1 means:
        # Vertex i connected to Vertex j
        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]

        # Color array
        #
        # Stores color assigned to each vertex
        #
        # Example:
        # [0,0,0,0]
        #
        # 0 means:
        # No color assigned yet
        self.colors = [0] * vertices

    # Function to add edge between two vertices
    def add_edge(self, u, v):

        # Since graph is undirected,
        # mark both directions
        #
        # Example:
        # 0 connected to 1
        # 1 connected to 0
        self.graph[u][v] = 1
        self.graph[v][u] = 1

    # Function to check whether color can be assigned safely
    #
    # This is Branch and Bound optimization part
    #
    # Invalid color choices are rejected early
    def is_safe(self, vertex, color):

        # Traverse all neighboring vertices
        for neighbor in range(self.V):

            # Check:
            # 1. Edge exists
            # 2. Neighbor already has same color
            #
            # If both true:
            # Cannot assign this color
            if self.graph[vertex][neighbor] == 1 and self.colors[neighbor] == color:
                return False

        # Safe color assignment found
        return True

    # Recursive Backtracking Function
    #
    # vertex represents current vertex
    #
    # We color vertices one by one
    def solve_graph_coloring(self, vertex):

        # ---------------- BASE CONDITION ----------------

        # If all vertices colored successfully
        #
        # Example:
        # vertex == total vertices
        #
        # Means solution found
        if vertex == self.V:
            return True

        # ---------------- TRY ALL COLORS ----------------

        # Try every possible color
        #
        # Example:
        # 1,2,3
        for color in range(1, self.num_colors + 1):

            # Check whether current color is safe
            if self.is_safe(vertex, color):

                # ---------------- ASSIGN COLOR ----------------

                # Assign color to current vertex
                self.colors[vertex] = color

                # ---------------- RECURSIVE CALL ----------------

                # Move to next vertex
                #
                # solve(0)
                # solve(1)
                # solve(2)
                # solve(3)
                if self.solve_graph_coloring(vertex + 1):
                    return True

                # ---------------- BACKTRACKING ----------------

                # If future coloring fails,
                # remove current color
                #
                # This is Backtracking
                #
                # Meaning:
                # Undo wrong choice
                self.colors[vertex] = 0

        # No valid color found
        return False

    # Function to print final solution
    def print_solution(self):

        print("\nColor Assigned to Vertices:\n")

        # Print color of every vertex
        for vertex in range(self.V):
            print("Vertex", vertex, "--> Color", self.colors[vertex])


# ---------------- DRIVER CODE ----------------

# Create graph object
#
# Graph has:
# 4 vertices
# 3 available colors
g = Graph(4, 3)

# ---------------- ADD EDGES ----------------

# Add connection between vertices

g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(0, 3)
g.add_edge(1, 2)
g.add_edge(2, 3)

# Graph structure:
#
#     1
#    / \
#   0---2
#    \ /
#     3

# ---------------- SOLVE PROBLEM ----------------

# Start coloring from vertex 0
if g.solve_graph_coloring(0):

    # Print final solution
    g.print_solution()

else:
    print("Solution does not exist")


# ---------------- IMPORTANT THEORY ----------------

# CONSTRAINT SATISFACTION PROBLEM (CSP)
#
# Variables:
# Vertices
#
# Domain:
# Available colors
#
# Constraints:
# Adjacent vertices cannot have same color


# BACKTRACKING
#
# Try color
# ↓
# If future fails
# ↓
# Remove color
# ↓
# Try another color


# BRANCH AND BOUND
#
# Invalid color choices are rejected early
#
# Example:
# If adjacent vertex already has same color,
# do not continue further
#
# This reduces unnecessary checking


# RECURSION FLOW
#
# solve(0)
# solve(1)
# solve(2)
# solve(3)
#
# Each recursive call colors one vertex


# TIME COMPLEXITY
#
# Worst Case:
# O(m^n)
#
# m = number of colors
# n = number of vertices


# SPACE COMPLEXITY
#
# O(n)
#
# Due to recursion stack and color array