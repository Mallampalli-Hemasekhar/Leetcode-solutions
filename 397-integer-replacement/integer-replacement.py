class Solution(object):
    def integerReplacement(self, n):
        c=0
        if n==1:
            return c
        while n!=1:
            if n%2==0:
                n=n//2
            elif n==3 or (n&3)==1:n-=1  
            else:
                n+=1
            c+=1
        return c

        