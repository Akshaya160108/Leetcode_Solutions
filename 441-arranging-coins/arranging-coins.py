def predicate(mid,n):
    #sum=0
    '''for i in range(1,mid+1):
        sum+=i
        if sum>n:
            return False
    return True'''#sum of n numbers
    return (mid*(mid+1)//2)<=n
class Solution:
    def arrangeCoins(self, n: int) -> int:
        low=0
        high=n
        ans=0
        while low<=high:
            mid=(low+high)//2
            if predicate(mid,n):
                low=mid+1
                ans=max(ans,mid)
            else:
                high=mid-1
        return ans