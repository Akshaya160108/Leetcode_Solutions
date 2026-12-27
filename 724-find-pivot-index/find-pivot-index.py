class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix=nums.copy()
        n=len(nums)
        for i in range(1,n):
            prefix[i]+=prefix[i-1]
        #return prefix
        for i in range(n):
            if i==0:
                if 0==prefix[n-1]-prefix[i]:
                    return i
            elif prefix[i-1]==prefix[n-1]-prefix[i]:
                return i
            #if i==n-1 and prefix[i-1]==0:
                #return i
        return -1