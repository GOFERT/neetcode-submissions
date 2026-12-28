class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        def check(k):
            count = 0
            for i in range(n):
                count += math.ceil(piles[i] / k)
            return count
        r = max(piles)
        l = 0
        res = max(piles)
        while r - l > 1:
            mid = (r+l) // 2
            totalh = check(mid)
            if totalh > h:
                l = mid
            elif totalh <= h:
                r = mid
                if res > mid:
                    res = mid
        return res
            

