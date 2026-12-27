class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        '''altitude=[]
        n=len(gain)
        altitude.append(0)
        maxaltitude=0
        for i in range(n):
            altitude.append(gain[i]+altitude[i-1])
            maxaltitude=max(maxaltitude,gain[i]+altitude[i-1])
        return maxaltitude'''
        currentaltitude=0
        maxaltitude=0
        n=len(gain)
        for i in range(n):
            currentaltitude+=gain[i]
            maxaltitude=max(maxaltitude,currentaltitude)
        return maxaltitude