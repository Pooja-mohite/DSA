class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        #brute force
        listt = []
        for i in range(len(nums1)):
            index = nums2.index(nums1[i])
            for j in range(index+1, len(nums2)):
                if nums1[i]< nums2[j]:
                    listt.append(nums2[j])
                    break
            else:
                listt.append(-1)
        return listt

        