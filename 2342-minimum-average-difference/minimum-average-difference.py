class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        sum=0
        count=0
        prefix=[0]*n
        suffix=[0]*n
        for i in range(n):
            sum+=nums[i]
            prefix[i]=(sum)//(i+1)
        sum=0
        for i in range(n-1,-1,-1):
            count+=1
            sum+=nums[i]
            suffix[i]=sum//count
        ans=[]
        for i in range(n-1):
            ans.append(abs(prefix[i]-suffix[i+1]))
        ans.append(abs(prefix[n-1])) 
        return ans.index(min(ans))