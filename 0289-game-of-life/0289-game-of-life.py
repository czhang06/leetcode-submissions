class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        len_y = len(board)
        len_x = len(board[0])

        neighbors = [(1,1), (1,-1), (-1,1), (-1,-1), (1,0), (-1,0), (0,1), (0,-1)]

        for y in range(len_y):
            for x in range(len_x):
                adjacent = 0
                for ay, ax in neighbors:
                    ny, nx = y + ay, x + ax
                    if 0 <= ny < len_y and 0 <= nx < len_x:
                        if board[ny][nx] == 1 or board[ny][nx] == 2:
                            adjacent += 1
                
                if board[y][x] == 1:
                    if adjacent < 2 or adjacent > 3:
                        board[y][x] = 2
                else:
                    if adjacent == 3:
                        board[y][x] = 3
        for y in range(len_y):
            for x in range(len_x):
                if board[y][x] == 2:
                    board[y][x] = 0
                if board[y][x] == 3:
                    board[y][x] = 1

        
                    