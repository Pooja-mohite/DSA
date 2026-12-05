class Solution(object):
    def merge(self, nums1, m, nums2, n):
        #brute force
        """for i in range(n):
            nums1[m+i] = nums2[i]
        nums1.sort()"""

        #optimized
        if n == 0:
            return
        if m == 0:
            nums1[n-1] = nums2[n-1]
            self.merge(nums1, m, nums2, n-1)
            return
        if nums1[m-1] > nums2[n-1]:
            nums1[m+n-1]= nums1[m-1]
            self.merge(nums1, m-1, nums2, n)
        else:
            nums1[m+n-1] = nums2[n-1]
            self.merge(nums1, m, nums2, n-1)
         
       
        
        