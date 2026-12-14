class Solution(object):
    def shipWithinDays(self, weights, days):
        """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """
        def ispossible(mx):
            day=1
            s=0
            for i in weights:
                s+=i
                if s>mx :
                    day+=1
                    s=i
            if day<=days:
                return True



        l=max(weights)
        r=sum(weights)
        while l<r:
            m=(l+r)//2
            if ispossible(m):
                r=m
            else:
                l=m+1
        return l
