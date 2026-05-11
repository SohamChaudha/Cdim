class NQueens:

    # Constructor Function
    # Automatically called when object is created
    def __init__(self, n):

        # Store number of queens / size of board
        self.n = n

        # Create chessboard initialized with 0
        # 0 means empty cell
        # 1 means queen placed
        self.board = [[0 for _ in range(n)] for _ in range(n)]

        # ---------------- BRANCH AND BOUND ARRAYS ----------------

        # Row array
        # Used to check whether queen already exists in row
       
        self.rows = [False] * n

        # Upper diagonal array
        # Formula:
        # row - col + (n - 1)
        #
        # Why?
        # Because row-col remains same for same upper diagonal
        #
        # Example:
        # (0,0) -> 0
        # (1,1) -> 0
        # (2,2) -> 0
        #
        # We add (n-1) to avoid negative indices
        #
        # Size = (2*n -1)
        # because total upper diagonals = 2n-1
        self.upperDiagonal = [False] * (2 * n - 1)

        # Lower diagonal array
        #
        # Formula:
        # row + col
        #
        # Why?
        # Because row+col remains same for same lower diagonal
        #
        # Example:
        # (0,3) -> 3
        # (1,2) -> 3
        # (2,1) -> 3
        #
        # Size = (2*n -1)
        self.lowerDiagonal = [False] * (2 * n - 1)

    # Function to print final chessboard
    def print_board(self):

        print("\nSolution for", self.n, "Queens:\n")

        # Traverse every row
        for i in range(self.n):

            # Traverse every column
            for j in range(self.n):

                # If value is 1
                # print Queen
                if self.board[i][j] == 1:
                    print("Q", end=" ")

                # Else print empty space
                else:
                    print(".", end=" ")

            # Move to next line after every row
            print()

    # Function to check whether queen can be placed safely
    #
    # This is the BRANCH AND BOUND optimization part
    #
    # Instead of checking entire board repeatedly,
    # we use arrays for fast checking
    def is_safe(self, row, col):

        # ---------------- ROW CHECK ----------------

        # If row already occupied
        # cannot place queen
        if self.rows[row]:
            return False

        # ---------------- UPPER DIAGONAL CHECK ----------------

        # Formula:
        # row - col + (n -1)
        #
        # If already occupied
        # cannot place queen
        if self.upperDiagonal[row - col + self.n - 1]:
            return False

        # ---------------- LOWER DIAGONAL CHECK ----------------

        # Formula:
        # row + col
        #
        # If already occupied
        # cannot place queen
        if self.lowerDiagonal[row + col]:
            return False

        # Safe position found
        return True

    # Recursive Backtracking Function
    #
    # col represents current column
    #
    # We place queens column by column
    def solve_nqueens(self, col):

        # ---------------- BASE CONDITION ----------------

        # If all queens placed successfully
        #
        # Example:
        # col = n
        #
        # Means solution found
        if col >= self.n:
            return True

        # ---------------- TRY EVERY ROW ----------------

        # Try placing queen in every row
        # of current column
        for row in range(self.n):

            # Check whether current position is safe
            if self.is_safe(row, col):

                # ---------------- PLACE QUEEN ----------------

                # Place queen on board
                self.board[row][col] = 1

                # ---------------- MARK ARRAYS ----------------

                # Mark row occupied
                self.rows[row] = True

                # Mark upper diagonal occupied
                self.upperDiagonal[row - col + self.n - 1] = True

                # Mark lower diagonal occupied
                self.lowerDiagonal[row + col] = True

                # ---------------- RECURSIVE CALL ----------------

                # Try placing remaining queens
                # in next columns
                #
                # solve(0)
                # solve(1)
                # solve(2)
                # solve(3)
                if self.solve_nqueens(col + 1):
                    return True

                # ---------------- BACKTRACKING ----------------

                # If future queen placement fails,
                # remove current queen
                #
                # This is BACKTRACKING
                #
                # Meaning:
                # Undo wrong choice
                self.board[row][col] = 0

                # Unmark row
                self.rows[row] = False

                # Unmark upper diagonal
                self.upperDiagonal[row - col + self.n - 1] = False

                # Unmark lower diagonal
                self.lowerDiagonal[row + col] = False

        # No valid position found
        return False


# ---------------- DRIVER CODE ----------------

# Input number of queens
n = int(input("Enter number of queens: "))

# Create object of class
obj = NQueens(n)

# Start solving from column 0
if obj.solve_nqueens(0):

    # Print final solution
    obj.print_board()

else:
    print("Solution does not exist")


# ---------------- IMPORTANT THEORY ----------------

# CONSTRAINT SATISFACTION PROBLEM (CSP)
#
# Variables:
# Queens
#
# Domain:
# Possible board positions
#
# Constraints:
# 1. No same row
# 2. No same column
# 3. No same diagonal


# BACKTRACKING
#
# Try position
# ↓
# If future fails
# ↓
# Remove queen
# ↓
# Try another position


# BRANCH AND BOUND
#
# We use helper arrays:
# rows[]
# upperDiagonal[]
# lowerDiagonal[]
#
# to reject invalid positions early
#
# This avoids unnecessary checking
# and makes program faster


# RECURSION FLOW
#
# solve(0)
# solve(1)
# solve(2)
# solve(3)
#
# Each function call handles one column


# TIME COMPLEXITY
#
# Worst Case:
# O(N!)


# SPACE COMPLEXITY
#
# O(N²)
#
# Due to chessboard storage