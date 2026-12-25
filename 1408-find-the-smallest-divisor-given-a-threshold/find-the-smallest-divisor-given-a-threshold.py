def predicate(mid,nums,threshold):
    count=0
    for x in nums:
        if x%mid==0:
            count+=x//mid
        else:
            count+=(x//mid)+1
        if count>threshold:
            return False
    return True

class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low=1
        high=max(nums)
        ans=max(nums)
        while low<=high:
            mid=(low+high)//2
            if predicate(mid,nums,threshold):
                high=mid-1
                ans=min(ans,mid)
            else:
                low=mid+1
        return ans