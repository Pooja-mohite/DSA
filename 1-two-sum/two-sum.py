class Solution(object):
    def twoSum(self, nums, target):
        #brute force
        #[2,7,11,15], tar = 9
        #check arr[0] + arr[1] == target? if yes return indexi and j
        n = len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return -1
        