class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        h_t={}
        for i in t:
            h_t[i]=h_t.get(i,0)+1
        for i in s:
            if i in h_t :
                h_t[i]-=1
                if h_t[i]==0:
                    h_t.pop(i)
        return list(h_t.keys())[0]
         