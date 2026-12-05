class Solution(object):
    def reverseString(self, s):
        #brute force
        """temp = []
        for i in range(len(s)-1, -1, -1):
            temp.append(s[i])
        for i in range(len(s)):
            s[i] = temp[i]"""

        def helper(left, right):
            if left >= right:
                return
            s[left], s[right] = s[right], s[left]
            helper(left+1, right-1)
        helper(0, len(s)-1)
        



       