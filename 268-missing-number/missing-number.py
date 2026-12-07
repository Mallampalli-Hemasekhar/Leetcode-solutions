class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a=len(nums)
        return (a*(a+1))//2 - sum(nums)