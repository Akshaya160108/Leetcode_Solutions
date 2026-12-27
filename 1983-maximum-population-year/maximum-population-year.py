class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        d={}
        for x in logs:
            for i in range(x[0],x[1]):
                if i in d:
                    d[i]+=1
                else:
                    d[i]=1
        maxi=max(d.values())
        mini=float('inf')
        for k,v in d.items():
            if v==maxi:
                mini=min(mini,k)
        return mini
