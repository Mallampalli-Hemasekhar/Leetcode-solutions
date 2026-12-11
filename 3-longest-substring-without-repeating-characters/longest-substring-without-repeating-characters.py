class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ajay=set()
        l=0
        res=0
        for r in range(len(s)):
            while s[r] in ajay:
                ajay.remove(s[l])
                l+=1
            ajay.add(s[r])
            res=max(res,len(ajay))
        return res