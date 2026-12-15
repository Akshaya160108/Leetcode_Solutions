class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        if k%2==0 or k%5==0:
            return -1
        '''arr=[]
        n=1
        while True:
            if n%k==0:
                return len(str(n))
            n=(n*10)+1
            if n%k in arr:
                return -1
            else:
                arr.append(n%k)'''
        rem=0
        for i in range(1,k+1):
            rem=((rem*10)+1)%k
            if rem==0:
                return i
        return -1