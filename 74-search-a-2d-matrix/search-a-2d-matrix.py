class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        low=0
        high=rows-1
        while low<=high:
            mid=(low+high)//2
            '''for i in range(cols):
                if target==matrix[mid][i]:
                    return True
                    break'''
            if target<matrix[mid][0]:
                high=mid-1
            elif target>matrix[mid][cols-1]:
                low=mid+1
            else:
                inlow=0
                inhigh=cols-1
                while inlow<=inhigh:
                    inmid=(inlow+inhigh)//2
                    if matrix[mid][inmid]==target:
                        return True
                    elif matrix[mid][inmid]<target:
                        inlow=inmid+1
                    else:
                        inhigh=inmid-1
                return False
        return False