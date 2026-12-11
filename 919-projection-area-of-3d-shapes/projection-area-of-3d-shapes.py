class Solution(object):
    def projectionArea(self, grid):
        #for top view- see non zero values, means count the numbers except 0, count num > 0
        # and for front view find max in rows and for side view -max in cols
        # and do addition of topview + frontview+ sidevew
        # brute force
        """n = len(grid)
        top_area = 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] > 0:
                    top_area = top_area+1
        
        front_area = 0
        for i in range(n):
            max_in_row = 0
            for j in range(n):
                if grid[i][j] > max_in_row:
                    max_in_row = grid[i][j]
            front_area = front_area + max_in_row

        side_area = 0
        for j in range(n):
            max_in_cols = 0
            for i in range(n):
                if grid[i][j] > max_in_cols:
                    max_in_cols = grid[i][j]
            side_area = side_area + max_in_cols

        return top_area + front_area +side_area"""

        #optimized
        n = len(grid)
        totalarea = 0
        for i in range(n):
            max_in_row = 0
            max_in_col = 0
            for j in range(n):
                if grid[i][j] > 0:
                    totalarea = totalarea + 1
                max_in_row = max(max_in_row, grid[i][j])
                max_in_col = max(max_in_col, grid[j][i])
            totalarea = totalarea + max_in_row + max_in_col
        return totalarea





        
        