class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        l = 0
        r = 1
        res = 1
        dub = set(s[0])
        while r < len(s):
            if s[r] not in dub:
                dub.add(s[r])
                res = max(res, r - l + 1)
                r += 1
            else:
                dub.remove(s[l])
                l += 1
        return res