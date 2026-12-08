class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        max_am = min(heights[l], heights[r]) * (r-l)
        while l < r:
            if heights[l] > heights[r]:
                max_am = max(max_am, min(heights[l], heights[r]) * (r-l))
                r -= 1
            else:
                max_am = max(max_am, min(heights[l], heights[r]) * (r-l))
                l += 1

        return max_am
