class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        a=[]
        i=0
        j=0
        while i<len(nums1) and j<len(nums2):
            if nums1[i]!=nums2[j]:
                j+=1
                
            else:
                k=j+1
                while k<len(nums2) and nums2[k]<=nums2[j]  :
                    k+=1
                if k < len(nums2):
                    a.append(nums2[k])
                else:
                    a.append(-1)
                i+=1
                j=0
        return a
