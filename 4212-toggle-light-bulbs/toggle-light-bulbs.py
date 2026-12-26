class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr=[]
        for x in bulbs:
            if x in arr:
                arr.remove(x)
            else:
                arr.append(x)
        return sorted(arr)