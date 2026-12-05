class Solution(object):
    def mySqrt(self, x):
        #brute force
        """i = 1
        while i * i <= x:
            i = i + 1
        return i - 1"""

        # optimized
        if x < 2:
            return x
        left = 0
        right = x // 2
        ans = 0
        while left <= right:
            mid = (left+right) // 2
            sqroot = mid*mid
            if sqroot == x:
                return mid
            elif sqroot < x:
                ans = mid
                left = mid+1
            else:
                right = mid-1
        return ans
       
        