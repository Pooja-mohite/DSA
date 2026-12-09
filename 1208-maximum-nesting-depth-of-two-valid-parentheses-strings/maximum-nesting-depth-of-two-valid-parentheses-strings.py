class Solution(object):
    def maxDepthAfterSplit(self, seq):
        ans = []
        count = 0
        for i in range(len(seq)):
            if seq[i] == "(":
                count = count+1
                if count%2 == 0:
                    ans.append(0)
                else:
                    ans.append(1)
            else:
                if count % 2 == 0:
                    ans.append(0)
                else:
                    ans.append(1)
                count = count - 1
        return ans


        
        