class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        max_am = 0
        while l < r:
            hl = heights[l] 
            hr = heights[r]
            if hl > hr:
                area = hr * (r - l)
                r -= 1
            else:
                area = hl * (r - l)
                l += 1
            if max_am < area:
                max_am = area
        return max_am
