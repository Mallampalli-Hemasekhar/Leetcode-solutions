class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        def backtrack(o,c,p):
            if n+n == len(p):
                res.append(p)
                return

            if o<n:
                backtrack(o+1,c,p+"(")
            if c<o:
                backtrack(o,c+1,p+")")

        backtrack(0,0,"")
        return res
        