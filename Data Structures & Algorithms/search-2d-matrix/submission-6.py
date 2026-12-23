class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        l, r = -1, ROWS * COLS
        while r-l > 1:
            m = l + (r - l) // 2
            row, col = m // COLS, m % COLS
            if target > matrix[row][col]:
                l = m 
            elif target < matrix[row][col]:
                r = m
            else:
                return True
        return False