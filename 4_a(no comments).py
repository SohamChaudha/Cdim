class NQueens:

    def __init__(self, n):
        self.n = n

        self.board = [[0 for _ in range(n)] for _ in range(n)]

        self.rows = [False] * n

        self.upperDiagonal = [False] * (2 * n - 1)

        self.lowerDiagonal = [False] * (2 * n - 1)

    def print_board(self):

        print("\nSolution for", self.n, "Queens:\n")

        for i in range(self.n):
            for j in range(self.n):

                if self.board[i][j] == 1:
                    print("Q", end=" ")

                else:
                    print(".", end=" ")

            print()

    def is_safe(self, row, col):

        if self.rows[row]:
            return False

        if self.upperDiagonal[row - col + self.n - 1]:
            return False

        if self.lowerDiagonal[row + col]:
            return False

        return True

    def solve_nqueens(self, col):

        if col >= self.n:
            return True

        for row in range(self.n):

            if self.is_safe(row, col):

                self.board[row][col] = 1

                self.rows[row] = True
                self.upperDiagonal[row - col + self.n - 1] = True
                self.lowerDiagonal[row + col] = True

                if self.solve_nqueens(col + 1):
                    return True

                self.board[row][col] = 0

                self.rows[row] = False
                self.upperDiagonal[row - col + self.n - 1] = False
                self.lowerDiagonal[row + col] = False

        return False


n = int(input("Enter number of queens: "))

obj = NQueens(n)

if obj.solve_nqueens(0):
    obj.print_board()

else:
    print("Solution does not exist")