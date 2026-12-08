class Solution(object):
    def isHappy(self, n):
        hash_set = set()
        while n != 1 and n not in hash_set:
            hash_set.add(n)
            s = 0
            for i in str(n):
                s += int(i)**2
            n = s
        return n==1