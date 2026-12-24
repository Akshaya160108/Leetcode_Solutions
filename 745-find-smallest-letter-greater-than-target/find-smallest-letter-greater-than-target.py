class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        #letters=list(set(letters))
        n=len(letters)
        low=0
        high=n-1
        while low<=high:
            mid=(low+high)//2;
            if letters[mid]==target:
                low=mid+1
            elif letters[mid]>target:
                high=mid-1
            else:
                low=mid+1

            if low==n:
                return letters[0]
        return letters[low]