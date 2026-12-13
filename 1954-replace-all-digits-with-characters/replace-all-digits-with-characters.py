class Solution(object):
    def replaceDigits(self, s):
        a=list(s)
        for i in range(len(a)):
            if a[i].isdigit():
                a[i]=chr(ord(a[i - 1]) + int(a[i]))
        return "".join(a)
        