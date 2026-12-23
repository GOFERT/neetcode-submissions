class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        flag = False
        for row in matrix:
            if flag:
                return True
            l = -1
            r = len(row)
            while r-l > 1:
                mid = (r+l) // 2
                if row[mid] > target:
                    r = mid
                elif row[mid] < target:
                    l = mid
                else:
                    return True
        return False