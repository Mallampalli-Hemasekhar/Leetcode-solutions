class Solution(object):
    def calPoints(self, ops):
        """
        :type operations: List[str]
        :rtype: int
        """
        l=[]
        for i in ops:
            if i == "C":
                l.remove(l[-1])
            elif i=="D":
                l.append(l[-1]+l[-1])
            elif i=="+":
                l.append(l[-1]+l[-2])
            else:   l.append(int(i)) 
        return sum(l)
        