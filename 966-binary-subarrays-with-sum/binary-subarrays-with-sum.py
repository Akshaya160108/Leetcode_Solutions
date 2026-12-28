class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        d={0:1}
        prefix=0
        count=0
        for x in nums:
            prefix+=x
            if prefix-goal in d:
                count+=d[prefix-goal]
            if prefix in d:
                d[prefix]+=1
            else:
                d[prefix]=1
        return count