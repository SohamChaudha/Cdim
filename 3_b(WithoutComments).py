# ----------------------------------------------------------
# Assignment:
# Implement Dijkstra's Algorithm using Greedy Search
# ----------------------------------------------------------

# heapq is used to create a Priority Queue (Min Heap)
# It always removes the element with minimum cost first
import heapq


# ----------------------------------------------------------
# GRAPH REPRESENTATION
# ----------------------------------------------------------
# Format:
# 'Node': [('Neighbor', Weight)]

graph = {

    # From A:
    # A -> B with cost 1
    # A -> C with cost 4
    'A': [('B', 1), ('C', 4)],

    # From B:
    # B -> C with cost 2
    # B -> D with cost 6
    'B': [('C', 2), ('D', 6)],

    # From C:
    # C -> D with cost 1
    'C': [('D', 1)],

    # D has no neighbors
    'D': []
}


# ----------------------------------------------------------
# DIJKSTRA FUNCTION
# ----------------------------------------------------------
# start = starting node
# goal = destination node

def dijkstra(start, goal):

    # ------------------------------------------------------
    # Priority Queue stores:
    # (current_cost, current_node, path_taken)
    #
    # Initially:
    # Cost = 0
    # Current node = start node
    # Path = [start]
    # ------------------------------------------------------

    pq = [(0, start, [start])]

    # Set to store visited nodes
    visited = set()

    # ------------------------------------------------------
    # Loop runs until priority queue becomes empty
    # ------------------------------------------------------

    while pq:

        # --------------------------------------------------
        # heappop() removes the node with minimum cost
        #
        # Example:
        # (0, 'A', ['A'])
        # --------------------------------------------------

        cost, node, path = heapq.heappop(pq)

        # --------------------------------------------------
        # If current node is goal node,
        # return shortest path and total cost
        # --------------------------------------------------

        if node == goal:
            return path, cost

        # --------------------------------------------------
        # Process node only if not visited
        # --------------------------------------------------

        if node not in visited:

            # Mark node as visited
            visited.add(node)

            # --------------------------------------------------
            # Get neighbors and weights of current node
            #
            # Example:
            # For A:
            # ('B',1)
            # ('C',4)
            # --------------------------------------------------

            for neighbor, weight in graph.get(node, []):

                # --------------------------------------------------
                # New cost =
                # Current cost + edge weight
                # --------------------------------------------------

                new_cost = cost + weight

                # --------------------------------------------------
                # New path =
                # old path + neighbor node
                # --------------------------------------------------

                new_path = path + [neighbor]

                # --------------------------------------------------
                # Push into priority queue
                #
                # Format:
                # (new_cost, neighbor, new_path)
                # --------------------------------------------------

                heapq.heappush(
                    pq,
                    (new_cost, neighbor, new_path)
                )


# ----------------------------------------------------------
# FUNCTION CALL
# ----------------------------------------------------------
# Find shortest path from A to D

path, total_cost = dijkstra('A', 'D')


# ----------------------------------------------------------
# PRINT OUTPUT
# ----------------------------------------------------------
# join() combines path nodes using ->
#
# Example:
# ['A','B','C','D']
#
# becomes:
# A -> B -> C -> D
# ----------------------------------------------------------

print("Shortest Path:", ' -> '.join(path))
print("Total Cost:", total_cost)