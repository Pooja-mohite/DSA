class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        #brute brute
        #calculate count 
        count = 0
        for stone in stones:
            for jewel in jewels:
                if stone == jewel:
                    count = count + 1
        return count
        