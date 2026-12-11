class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l=0
        total=sum(nums[:k])
        res=total
        for r in range(k,len(nums)):
            total+=(nums[r]-nums[l])

            res=max(res,total)
            l+=1
        return res/k
