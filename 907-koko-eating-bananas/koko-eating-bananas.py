def predicate(mid,piles,h):
    count=0
    for x in piles:
        count+=(x+mid-1)//mid
        if count>h:
            return False
    return True
    
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low=1
        high=max(piles)
        ans=max(piles)
        while low<=high:
            mid=(low+high)//2
            if predicate(mid,piles,h):
                high=mid-1
                ans=min(ans,mid)
            else:
                low=mid+1
        return ans