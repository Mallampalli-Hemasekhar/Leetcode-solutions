class Solution:
    def totalFruit(self, f: list[int]) -> int:
        l=0
        b={}
        total,res=0,0
        for r in range(len(f)):
            b[f[r]]=b.get(f[r],0)+1

            total+=1

            while len(b)>2:
                b[f[l]]-=1
                total-=1
                if b[f[l]]==0:
                    b.pop(f[l])
                l+=1
            res=max(res,total)
        return res
