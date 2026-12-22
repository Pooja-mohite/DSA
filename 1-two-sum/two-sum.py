class Solution(object):
    def twoSum(self, nums, target):
        # brue force
        # [3,2,4] = 3+2 = 5, 3+4= 7 and 2+4 = 6 then return 1 and 2 [ 1,2]
        n = len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return -1
        