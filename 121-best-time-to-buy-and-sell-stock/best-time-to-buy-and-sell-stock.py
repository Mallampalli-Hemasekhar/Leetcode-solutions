class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        a=[]
        i=0
        j=i+1
        while i<j and j<len(prices):
            if prices[i]>prices[j]:
                i=j
                j=i+1
            else:
                a.append(prices[j]-prices[i])
                j+=1
        if len(a)>0:
            return max(a)
        else:
            return 0