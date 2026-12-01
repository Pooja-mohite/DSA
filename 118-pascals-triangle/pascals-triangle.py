class Solution(object):
    def generate(self, numRows):
        #brute force
        # n=2 
        
        ans = [[1]]
        for i in range(numRows - 1):
            pre_row = ans[-1]
            new_row = [1]
            n = len(pre_row)
            for j in range(n-1):
                new_row.append(pre_row[j]+ pre_row[j+1])
            new_row.append(1)
            ans.append(new_row)
        return ans
        
        