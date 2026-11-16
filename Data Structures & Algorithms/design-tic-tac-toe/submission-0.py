class TicTacToe:

    def __init__(self, n: int):
        # board with nxn size
        # 1 represents where player 1 does move
        # 2 reps where p2 moves
        # 0 is empty
        self.board = [[0 for _ in range(n)] for _ in range(n)]
        self.n = n

    def move(self, row: int, col: int, player: int) -> int:
        # every time we move, insert player num into the row col
        # we check 4 dirs to see if the player won
            # check col
            # check row
            
            # check diag going right and down
            # check diag going left and down
        # 4n operation
        board = self.board
        board[row][col] = player
        n = self.n

        for c in range(n + 1):
            if c == n:
                return player
            if board[row][c] != player:
                break

        for r in range(n + 1):
            if r == n:
                return player
            if board[r][col] != player:
                break
        
        for rc in range(n + 1):
            if rc == n:
                return player
            if board[rc][rc] != player:
                break

        for rc in range(n + 1):
            r = rc
            c = n - r - 1

            if rc == n:
                return player
            if board[r][c] != player:
                break
        
        return 0



# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)
