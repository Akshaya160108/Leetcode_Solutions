class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        n=len(nums)
        prefix=[]
        prefix.append(nums[0])
        for i in range(1,n):
            prefix.append(nums[i]+prefix[i-1])
        suffix=[0]*n
        suffix[n-1]=nums[n-1]
        for i in range(n-2,-1,-1):
            suffix[i]=nums[i]+suffix[i+1]
        count=0
        for i in range(n-1):
            if prefix[i]>=suffix[i+1]:
                count+=1
        return count