class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        dic={}
        for i in range(len(nums1)):
            dic[nums1[i]] = i
        res=[-1]*len(nums1)
        stack=[]

        for i in nums2:
            while stack and i>stack[-1]:
                res[dic[stack.pop()]]=i
            if i in nums1: stack.append(i)
        return res
