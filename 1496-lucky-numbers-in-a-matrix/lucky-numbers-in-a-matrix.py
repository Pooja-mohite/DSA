class Solution(object):
    def luckyNumbers(self, matrix):
        #brute force
        """rows = len(matrix)
        cols = len(matrix[0])
        ans = []
        for i in range(rows):
            for j in range(cols):
                current = matrix[i][j]
                row_min = (current == min(matrix[i]))
                col_max = (current == max(matrix[k][j] for k in range(rows)))
                if row_min and col_max:
                    ans.append(current)
        return ans"""

        # optimized solution
        #calculate min no. in row and then max num in column and check no. whether it is present in both that no. i slucky no.
        rows = len(matrix)
        cols = len(matrix[0])
        row_min = []
        for i in range(rows):
            row_min.append(min(matrix[i])) 

        col_max = []
        for j in range(cols):
            max_val = matrix[0][j]
            for i in range(rows):
                if matrix[i][j] > max_val:
                    max_val = matrix[i][j]
            col_max.append(max_val)
        ans = []
        for num in row_min:
            if num in col_max:
                ans.append(num)
        return ans

