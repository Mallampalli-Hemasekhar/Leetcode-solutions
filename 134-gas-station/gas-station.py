class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        if sum(gas)<sum(cost):
            return -1
        ans=0
        dif=0
        for i in range(len(gas)):
            dif+=(gas[i]-cost[i])

            if dif<0:
                dif=0
                ans=i+1
                
        return ans
