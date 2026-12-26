def predicate(mid,time,total):
    count=0
    for x in time:
        count+=mid//x
    if count<total:
        return False
    return True

class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        low=1
        high=min(time)*totalTrips
        ans=high
        while low<=high:
            mid=(low+high)//2
            if predicate(mid,time,totalTrips):
                ans=min(ans,mid)
                high=mid-1
            else:
                low=mid+1
        return ans