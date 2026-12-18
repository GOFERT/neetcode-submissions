class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        j = 1
        i = 0
        res = 0
        while j < len(prices):
            if prices[i] < prices[j]:
                res = max(res, prices[j] - prices[i])
            else:
                i = j
            j += 1
        return res