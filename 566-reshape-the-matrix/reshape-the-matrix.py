class Solution(object):
    def matrixReshape(self, mat, r, c):
        #Brute force
        """rows = len(mat)
        cols = len(mat[0])
        if rows*cols != r*c:
            return mat
        llist = []
        for i in range(rows):
            for j in range(cols):
                llist.append(mat[i][j])
        ans = []
        for i in range(0, len(llist), c):
            ans.append(llist[i: i+c])
        return ans"""

        #optimal solution(row_col pointers)
        rows = len(mat)
        cols = len(mat[0])
        if rows*cols != r*c:
            return mat
        ans = [[0]*c for _ in range(r)]
        new_r = 0
        new_c= 0
        for i in range(rows):
            for j in range(cols):
                ans[new_r][new_c] = mat[i][j]
                new_c = new_c + 1
                if new_c == c:
                    new_c = 0
                    new_r = new_r + 1
        return ans
        