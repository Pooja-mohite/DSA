class Solution(object):
    def isToeplitzMatrix(self, matrix):
        #Brute force logic
        #traverse the matrix, check first element, store its value,
        #then traverse full matrix and check every element is equal to first saved element , if it is then true otherwise false
        """row = len(matrix)
        col = len(matrix[0])
        for i in range(row):
            for j in range(col):
                first_value = matrix[i][j]
                curr_row = i + 1
                curr_col = j + 1
                while curr_row < row and curr_col < col:
                    if matrix[curr_row][curr_col] != first_value:
                        return False
                    curr_row = curr_row+1
                    curr_col = curr_col + 1
        return True"""
        #optimized
        #top left neighbor element check foe whole matrix and return true if it is same else return false
        row = len(matrix)
        col = len(matrix[0])
        for i in range(1, row):
            for j in range(1, col):
                if matrix[i][j] != matrix[i-1][j-1]:
                    return False
        return True


        
        