class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix=[]
        prefix.append(nums[0])
        for i in range(1,len(nums)):
            prefix.append(nums[i]+prefix[i-1])
        return prefix