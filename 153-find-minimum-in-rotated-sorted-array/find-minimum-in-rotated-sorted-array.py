class Solution:
    def findMin(self, nums: list[int]) -> int:
        l=0
        r=len(nums)-1
        ans=nums[0]
        while l<=r:
            m=(l+r)//2
            
            if nums[m]>nums[r]:
                l=m+1
            else:
                r=m-1
            ans=min(ans,nums[m])
             
        return ans
            