class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                s = (i - index) * height
                res = max(res, s)
                start = index

            stack.append((start, h))
        for ind, hei in stack:
            s = (len(heights) - ind)*hei
            res = max(res, s)
        return res