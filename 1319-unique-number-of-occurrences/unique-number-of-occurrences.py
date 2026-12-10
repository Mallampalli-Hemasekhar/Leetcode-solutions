class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        l=[]
        h_arr={}
        for i in arr:
            h_arr[i]=h_arr.get(i,0)+1
        l.append(list(h_arr.values()))
        if len(l[0])==len(set(l[0])):
            return True
        return False

            


        
