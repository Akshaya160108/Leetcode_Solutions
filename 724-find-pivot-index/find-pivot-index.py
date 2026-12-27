class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        '''prefix=nums.copy()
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
        return -1'''
        n=len(nums)
        prefix=[0]*n
        prefix[0]=nums[0]
        for i in range(1,n):
            prefix[i]=nums[i]+prefix[i-1]
        suffix=[0]*n
        suffix[n-1]=nums[n-1]
        for i in range(n-2,-1,-1):
            suffix[i]=suffix[i+1]+nums[i]
        for i in range(n):
            left = prefix[i-1] if i > 0 else 0
            right = suffix[i+1] if i < n-1 else 0
            if left == right:
                return i
        return -1