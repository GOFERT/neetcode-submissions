class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = r = 0

        data = defaultdict(int)
        for i in range(len(s1)):
            data[s1[i]] += 1
        check = defaultdict(int)
        check[s2[0]] += 1
        if data == check:
            return True
        while r < len(s2)-1:
            if (r-l+1) < len(s1):
                r += 1
                check[s2[r]] += 1
            else:
                r += 1
                check[s2[r]] += 1
                check[s2[l]] -= 1
                if check[s2[l]] == 0:
                    del check[s2[l]]
                l += 1
            if check == data:
                return True
        return False
