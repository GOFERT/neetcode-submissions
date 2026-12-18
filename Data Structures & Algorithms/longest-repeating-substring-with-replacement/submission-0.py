class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        storage = defaultdict(int)
        n = len(s)
        l = 0
        for r in range(n):
            storage[s[r]] += 1
            while storage and (r - l + 1) - max(storage.values()) > k:
                storage[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res