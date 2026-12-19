class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        #brute force
        """listt = []
        for i in range(len(nums1)):
            index = nums2.index(nums1[i])
            for j in range(index+1, len(nums2)):
                if nums1[i]< nums2[j]:
                    listt.append(nums2[j])
                    break
            else:
                listt.append(-1)
        return listt"""

        #use stack and dictionary
        stack = []
        dictry = {}
        result = []
        for num in nums2:
            while len(stack) > 0 and num > stack[-1]:
                smallnum = stack.pop()
                dictry[smallnum]= num
            stack.append(num)
        for i in nums1:
            if i in dictry:
                result.append(dictry[i])
            else:
                result.append(-1)
        return result


             

        