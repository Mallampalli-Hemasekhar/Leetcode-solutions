class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        
        old = image[sr][sc]
        if old == color:
            return image
        row , col = len(image) , len(image[0])

        def dfs(r , c):
            if -1 in (r,c) or r == row or c == col or image[r][c]!= old:
                return 
            
            image[r][c] = color
            dfs(r - 1 , c)
            dfs(r , c - 1) 
            dfs(r + 1  , c)
            dfs(r , c + 1)
        
        dfs(sr, sc)
        return image     
        