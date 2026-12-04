class Solution(object):
    def isPerfectSquare(self, num):
        #brute force
        """i = 1
        sq = i*i
        while sq <= num:
            if sq == num:
                return True
                i = i + 1
        return False"""
        
        # optimized
        left = 1
        right = num
        while left <= right:
            mid = (left+right)//2
            sq = mid*mid
            if sq == num:
                return True
            elif sq < num:
                left = mid + 1
            else:
                right = mid - 1
        return False