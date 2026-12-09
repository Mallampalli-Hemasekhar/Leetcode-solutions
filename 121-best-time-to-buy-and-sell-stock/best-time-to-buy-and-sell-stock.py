class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit=0
        i=0
        j=i+1
        while i<j and j<len(prices):
            if prices[i]>prices[j]:
                i=j
                j=i+1
            else:
                profit=max(profit,(prices[j]-prices[i]))
                j+=1
        return profit