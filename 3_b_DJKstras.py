import heapq

# 1. Graph: (neighbor, edge_weight)
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 6)],
    'C': [('D', 1)],
    'D': []
}

def dijkstra(start, goal):

    # pq stores: (current_cost, current_node, path)
    pq = [(0, start, [start])]

    visited = set()

    while pq:

        cost, node, path = heapq.heappop(pq)

        if node == goal:
            return path, cost

        if node not in visited:

            visited.add(node)

            for neighbor, weight in graph.get(node, []):

                # Add actual edge weight
                heapq.heappush(
                    pq,
                    (cost + weight, neighbor, path + [neighbor])
                )

# Execution
path, total_cost = dijkstra('A', 'D')

print(f"Shortest Path: {' -> '.join(path)}, Cost: {total_cost}")