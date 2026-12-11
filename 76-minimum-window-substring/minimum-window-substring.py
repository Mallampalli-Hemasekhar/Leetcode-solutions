class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if len(s)<len(t): return ""

        d_s,d_t={},{}
        for i in t:
            d_t[i] = d_t.get(i,0)+1

        l,having,total=0,0,len(d_t)
        length,res=float('inf'),[-1,-1]

        for r in range(len(s)):
            c=s[r]
            d_s[c]=d_s.get(c,0)+1

            if c in d_t and d_s[c]==d_t[c]:
                having+=1

            while having == total:
                if (r-l+1)<length:
                    res = [l,r]
                    length=(r-l+1)
                d_s[s[l]]-=1
                if s[l] in d_t and d_s[s[l]]<d_t[s[l]]:
                    having-=1

                l+=1
        return s[res[0]:res[1]+1] if length !=float('inf') else ""