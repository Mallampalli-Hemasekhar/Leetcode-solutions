class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res=[]
        def backtrack(nums,path):
            if nums==[]:
                res.append(path)
                return
            for i in range(len(nums)):
                backtrack(nums[:i]+nums[i+1:] , path+[nums[i]])
        backtrack(nums,[])
        return res


        