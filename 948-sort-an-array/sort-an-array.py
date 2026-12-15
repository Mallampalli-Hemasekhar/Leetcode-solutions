class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        
        def merge_sort(nums):
            if len(nums)<=1:
                return nums
            mid=len(nums)//2
            left=merge_sort(nums[:mid])
            right=merge_sort(nums[mid:])


            i=0
            j=0
            res=[]
            while i<len(left) and j<len(right):
                if left[i]<right[j]:
                    res.append(left[i])
                    i+=1
                else:
                    res.append(right[j])
                    j+=1
            res.extend(left[i:])
            res.extend(right[j:])

            return res
        return merge_sort(nums)

                