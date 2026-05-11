import heapq

N = 5

# Used to store information about each cell/node
class Node:

    # Constructor
    def __init__(self, x, y, g, h):

        # x coordinate (row number)
        self.x = x

        # y coordinate (column number)
        self.y = y

        # Actual cost from start node
        self.g = g

        # Heuristic cost (estimated distance to goal)
        self.h = h

        # Total cost
        # f(n) = g(n) + h(n)
        self.f = g + h

    # Function used by priority queue
    # Node with smaller f value gets higher priority
    def __lt__(self, other):
        return self.f < other.f


# Heuristic Function
# Manhattan Distance Formula
# h(n) = |x1-x2| + |y1-y2|
def heuristic(x1, y1, x2, y2):

    return abs(x1 - x2) + abs(y1 - y2)


# Function to check whether cell is inside grid
def isValid(x, y):

    return 0 <= x < N and 0 <= y < N


# A* Search Algorithm Function
def AStar(grid, start, goal):

    # Open List (Priority Queue)
    # Stores nodes to be explored
    openList = []

    # Closed List
    # Keeps track of visited nodes
    closedList = [[False for _ in range(N)] for _ in range(N)]

    # Create starting node
    startNode = Node(

        # Start x coordinate
        start[0],

        # Start y coordinate
        start[1],

        # g value = 0 because starting point
        0,

        # Calculate heuristic value
        heuristic(start[0], start[1], goal[0], goal[1])
    )

    # Insert start node into priority queue
    heapq.heappush(openList, startNode)

    # Possible movement directions

    # Up, Down, Left, Right
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    print("Path (visited nodes):")

    # Loop runs until open list becomes empty
    while openList:

        # Remove node having minimum f value
        current = heapq.heappop(openList)

        # Current node coordinates
        x = current.x
        y = current.y

        # Skip node if already visited
        if closedList[x][y]:
            continue

        # Mark current node as visited
        closedList[x][y] = True

        # Print visited node
        print(f"({x},{y})", end=" ")

        # Check if goal node reached
        if (x, y) == goal:

            print("\nGoal reached!")
            return

        # Explore neighboring nodes
        for i in range(4):

            # New x coordinate
            nx = x + dx[i]

            # New y coordinate
            ny = y + dy[i]

            # Check:
            # 1. Valid cell
            # 2. Not obstacle
            # 3. Not already visited
            if isValid(nx, ny) and grid[nx][ny] == 0 and not closedList[nx][ny]:

                # Increase path cost by 1
                g = current.g + 1

                # Calculate heuristic value
                h = heuristic(nx, ny, goal[0], goal[1])

                # Create neighbor node
                neighbor = Node(nx, ny, g, h)

                # Insert neighbor into priority queue
                heapq.heappush(openList, neighbor)

    # If goal cannot be reached
    print("\nNo path found!")


# Driver Code

# Grid representation
# 0 = Free path
# 1 = Obstacle/Wall
grid = [

    [0, 1, 0, 0, 0],

    [0, 1, 0, 1, 0],

    [0, 0, 0, 1, 0],

    [1, 1, 0, 0, 0],

    [0, 0, 0, 1, 0]
]

# Starting position
start = (0, 0)

# Goal position
goal = (4, 4)

# Function call
AStar(grid, start, goal)