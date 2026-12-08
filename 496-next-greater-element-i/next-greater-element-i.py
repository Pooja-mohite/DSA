class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        llist = []
        for i in range(len(nums1)):
            start_indx = nums2.index(nums1[i])
            for j in range(start_indx + 1,len(nums2)):
                if nums1[i] < nums2[j]:
                    llist.append(nums2[j])
                    break
            else:
                llist.append(-1)
        return llist