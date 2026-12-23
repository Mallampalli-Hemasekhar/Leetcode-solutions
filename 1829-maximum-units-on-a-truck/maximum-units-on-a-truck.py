class Solution(object):
    def maximumUnits(self, boxTypes, truckSize):
        """
        :type boxTypes: List[List[int]]
        :type truckSize: int
        :rtype: int
        """
        boxTypes.sort(key=lambda a:a[1],reverse=True)
        res=0
        for i in range(len(boxTypes)):
            if boxTypes[i][0]<truckSize:
                res+=(boxTypes[i][0]*boxTypes[i][1])
                truckSize-=boxTypes[i][0]

            else:
                res+=(truckSize*boxTypes[i][1])
                break

        return res
