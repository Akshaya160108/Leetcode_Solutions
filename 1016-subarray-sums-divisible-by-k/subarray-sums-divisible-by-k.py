class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        prefix=0
        d={0:1}
        count=0
        for x in nums:
            prefix+=x
            rem=prefix%k
            if rem in d:
                count+=d[rem]
            if rem in d:
                d[rem]+=1
            else:
                d[rem]=1
        return count