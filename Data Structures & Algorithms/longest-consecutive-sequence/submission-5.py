class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        res = 0
        nums = set(nums)
        for num in nums:
            if num - 1 not in nums:
                lenght = 1
                while num + lenght in nums:
                    lenght += 1
                res = max(res, lenght)
        return res