class Solution(object):
    def uniquePathsWithObstacles(self, og):
        """
        :type obstacleGrid: List[List[int]]
        :rtype: int
        """
        if og[0][0] ==1 or og[-1][-1]==1:
            return 0
        row,col=len(og),len(og[0])
        dp=[0]*col
        dp[0]=1

        for i in range(row):
            for j in range(col):
                if i==0 and j==0:
                    continue

                if og[i][j]==1:
                    dp[j]=0

                elif j>0:
                    dp[j]=dp[j] + dp[j-1]

        return dp[-1]

