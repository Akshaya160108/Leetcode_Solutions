def predicate(mid,arr):
    count=mid
    for x in arr:
        count+=x
        if count<1:
            return False
    return True
class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        start=10001
        low=1
        high=10001
        while low<=high:
            mid=(low+high)//2
            if predicate(mid,nums):
                high=mid-1
                start=min(start,mid)
            else:
                low=mid+1
        return start