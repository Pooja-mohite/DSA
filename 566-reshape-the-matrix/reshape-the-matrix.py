class Solution(object):
    def matrixReshape(self, mat, r, c):
        rows = len(mat)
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
        return ans
        
        