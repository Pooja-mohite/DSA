class Solution(object):
    def moveZeroes(self, nums):
        """n = len(nums)
        for i in range(n):
            if nums[i] == 0:
                for j in range(i+1, n):
                    if nums[j] != 0:
                        nums[i], nums[j] = nums[j], nums[i]
                        break"""

        #optimized 
        n = len(nums)
        j = 0
        for i in range(n):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j = j + 1

               
        




        
        