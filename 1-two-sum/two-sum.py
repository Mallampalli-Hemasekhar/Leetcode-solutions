class Solution(object):
    def twoSum(self, nums, target):
        hash_map = {}
        for i in range(len(nums)):
            re = target-nums[i]
            if re in hash_map:
                return [i,hash_map[re]]
            else:
                hash_map[nums[i]] = i
             
            
        