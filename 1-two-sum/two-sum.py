class Solution(object):
    def twoSum(self, nums, target):
        #brute force
        #[2,7,11,15], tar = 9
        #check arr[0] + arr[1] == target? if yes return indexi and j
        '''n = len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return -1'''

        #Hashmap
        '''hashmap= {}
        n = len(nums)
        for i in range(n):
            ans = target - nums[i]
            if ans in hashmap:
                return [hashmap[ans] , i]
            hashmap[nums[i]] = i
        return -1'''

        #two pointers
        n = len(nums)
        arr = []
        for i in range(n):
            arr.append((nums[i], i))
        arr.sort()
        l = 0
        r = n -1
        while l < r:
            suum = arr[l][0] + arr[r][0]
            if suum == target:
                return [arr[l][1], arr[r][1]]
            elif suum < target:
                l = l+1
            else:
                r = r - 1
        return -1
       