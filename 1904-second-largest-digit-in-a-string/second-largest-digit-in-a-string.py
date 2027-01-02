class Solution:
    def secondHighest(self, s: str) -> int:
        '''largest=float('inf')
        seclargest=float('inf')
        for x in s:
            if x>="0" and x<="9":
                if int(x)>largest:
                    largest=int(x)
                    seclargest=largest
        if seclargest:
            return seclargest
        return -1'''
        s1=set()
        for x in s:
            if x>="0" and x<="9":
                s1.add(int(x))
        ans=list(s1)
        ans.sort()
        if len(ans)>=2:
            return ans[-2]
        return -1