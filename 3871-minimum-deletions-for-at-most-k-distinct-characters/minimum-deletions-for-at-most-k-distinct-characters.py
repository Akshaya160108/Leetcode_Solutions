class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for x in s:
            if x in d:
                d[x]+=1
            else:
                d[x]=1
        d_items=d.items()
        d_values=list(d.values())
        d_values.sort()
        if len(d_items)==k:
            return 0
        elif len(d_items)<k:
            return 0
        else:
            rem=len(d_items)-k
            return sum(d_values[:rem])
