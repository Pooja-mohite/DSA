class Solution(object):
    def twoSum(self, nums, target):
        # brue force
        # [3,2,4] = 3+2 = 5, 3+4= 7 and 2+4 = 6 then return 1 and 2 [ 1,2]
        """n = len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return -1"""

        # 2 pointers
        #sort the array then use i=0 and j = n-1
        #if arr[i]+arr[j] == target, then return indexes otherwise, check if addition < target: then i++ else j--
        n = len(nums)
        arr = []
        for i in range(n):
            arr.append((nums[i], i))
        arr.sort()
        left = 0
        right = n-1
        while left < right:
            add = arr[left][0] + arr[right][0]
            if add == target:
                return [arr[left][1], arr[right][1]]
            elif add < target:
                left += 1
            else:
                right -= 1
        return arr

        