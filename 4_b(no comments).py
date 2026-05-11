class Graph:

    def __init__(self, vertices, num_colors):

        self.V = vertices

        self.num_colors = num_colors

        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]

        self.colors = [0] * vertices

    def add_edge(self, u, v):

        self.graph[u][v] = 1
        self.graph[v][u] = 1

    def is_safe(self, vertex, color):

        for neighbor in range(self.V):

            if self.graph[vertex][neighbor] == 1 and self.colors[neighbor] == color:
                return False

        return True

    def solve_graph_coloring(self, vertex):

        if vertex == self.V:
            return True

        for color in range(1, self.num_colors + 1):

            if self.is_safe(vertex, color):

                self.colors[vertex] = color

                if self.solve_graph_coloring(vertex + 1):
                    return True

                self.colors[vertex] = 0

        return False

    def print_solution(self):

        print("\nColor Assigned to Vertices:\n")

        for vertex in range(self.V):
            print("Vertex", vertex, "--> Color", self.colors[vertex])


g = Graph(4, 3)

g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(0, 3)
g.add_edge(1, 2)
g.add_edge(2, 3)

if g.solve_graph_coloring(0):

    g.print_solution()

else:
    print("Solution does not exist")