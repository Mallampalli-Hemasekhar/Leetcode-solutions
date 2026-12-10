class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        d1={}
        d2={}
        if len(s)!=len(t):
            return False

        for i,j in zip(s,t):
            if i in d1 and d1[i]!=j:
                return False
            if j in d2 and d2[j]!=i:
                return False
            d1[i]=j
            d2[j]=i
        return True
