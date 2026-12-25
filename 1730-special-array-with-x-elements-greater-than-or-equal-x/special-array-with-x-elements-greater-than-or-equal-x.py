def predicate(mid,n,nums):
    count=0
    for i in range(n):
        if nums[i]>=mid:
            count+=1
    return count
class Solution:
    def specialArray(self, nums: list[int]) -> int:
        low=0
        high=max(nums)
        n=len(nums)
        while low<=high:
            mid=(low+high)//2
            count=predicate(mid,n,nums)
            if count==mid:
                return mid
            elif count>mid:
                low=mid+1
            else:
                high=mid-1
        return -1