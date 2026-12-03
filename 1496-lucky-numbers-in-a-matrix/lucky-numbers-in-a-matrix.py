class Solution(object):
    def luckyNumbers(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        ans = []
        for i in range(rows):
            for j in range(cols):
                current = matrix[i][j]
                row_min = (current == min(matrix[i]))
                col_max = (current == max(matrix[k][j] for k in range(rows)))
                if row_min and col_max:
                    ans.append(current)
        return ans