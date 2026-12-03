class Solution(object):
    def diagonalSum(self, mat):
        #   0 1 2 
        # 0 1 2 3
        # 1 4 5 6
        # 2 7 8 9
        # 1 + 5 + 9 = [i+i]
        # 3 + 7 = [0,2]+ [1,1] +[2,0] = [i] [n-1-i]

        n = len(mat)
        suum = 0
        for i in range(n):
            suum = suum + mat[i][i]
            if i != n - 1 -i:
                suum = suum + mat[i] [n-1-i]
        return suum

            

        
        