class Solution(object):
    def maximumWealth(self, accounts):
        #   0 1 2
        # 0 1 2 3
        # 1 3 2 1
        #brute force
        max_wealth = 0
        for i in range(len(accounts)):
            suum = 0
            for j in range(len(accounts[0])):
                suum = suum + accounts[i][j] 
                if suum > max_wealth:
                    max_wealth = suum
        return max_wealth



