class Solution(object):
    def spiralOrder(self, matrix):
        res=[]
        while matrix:
            res+=matrix.pop(0) if matrix else []
            if matrix and matrix[0]:
                for i in matrix:
                    res+=[i.pop()]
            res+=matrix.pop()[::-1] if matrix else []
            if matrix and matrix[0]:
                for i in matrix[::-1]:
                    res+=[i.pop(0)]

        return res
        