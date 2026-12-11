class Solution(object):
    def numRookCaptures(self, board):
        #brute force
        # find first R
        # go up if b comes stop there, if p came, increase count by 1 and stop there
        # same for down, left, rigt
        """row = 0
        col = 0
        for i in range(8):
            for j in range(8):
                if board[i][j] == "R":
                    row = i
                    col = j
                    break
        
        captures = 0
        for i in range(row-1, -1, -1):
            if board[i][col] == "B":
                break
            if board[i][col] == "p":
                captures = captures + 1
                break
        for i in range(row+1, 8):
            if board[i][col] == 'B':
                break
            if board[i][col] == "p":
                captures = captures + 1
                break
        for j in range(col-1, -1, -1):
            if board[row][j] == "B":
                break
            if board[row][j] == "p":
                captures = captures + 1
                break
        for j in range(col + 1, 8):
            if board[row][j] == "B":
                break
            if board[row][j] == "p":
                captures = captures + 1
                break
        return captures"""

        #optimized use dierction array
        row = 0
        col= 0
        for i in range(8):
            for j in range(8):
                if board[i][j] == "R":
                    row =i
                    col = j
                    break
        captures = 0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            r = row + dr
            c = col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                if board[r][c] == 'B':
                    break
                if board[r][c] == 'p': 
                    captures = captures + 1
                    break
                r = r + dr
                c = c+ dc
        return captures










        