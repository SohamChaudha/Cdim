#We will be implementing dfs bfs 
from collections import deque
class Graph:
    def __init__(self):
        self.graph = {}

    def add_edges(self,u,v):
        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u) #Creates an undirected graph

    def bfs(self,start):
        visited = set()
        queue = deque()

        visited.add(start)
        queue.append(start)

        print("BFS Traversal")

        while queue:
            u = queue.popleft()
            print(u , end = " ")
            for v in self.graph[u]:
                if(v not in visited):
                    visited.add(v)
                    queue.append(v)
    def dfs(self,u,visited):
        visited.add(u)
        print(u, end = " ")

        for v in self.graph[u]:
            if v not in visited:
                self.dfs(v , visited)

g = Graph()
g.add_edges("A","B")
g.add_edges("A","C")
g.add_edges("B","D")
g.add_edges("B","E")
g.add_edges("C","F")
g.add_edges("C","G")
g.add_edges("E","H")

g.bfs("A")

print("\n")

print("Dfs traversal")
visited = set()
g.dfs("A",visited)