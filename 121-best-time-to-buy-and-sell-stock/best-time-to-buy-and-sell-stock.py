class Solution(object):
    def maxProfit(self, prices):
        #brute force
        #find max profit and return
        '''n = len(prices)
        max_profit = 0
        for i in range(n):
            for j in range(i+1, n):
                diff = prices[j] - prices[i]
                max_profit = max(max_profit, diff)
        return max_profit'''

        #two pointers
        n = len(prices)
        l = 0
        r = 1
        max_profit = 0
        while r < n:
            if prices[l] < prices[r]:
                diff = prices[r] - prices[l]
                max_profit = max(max_profit, diff)
            else:
                l = r
            r = r+1
        return max_profit





                
                
       
        