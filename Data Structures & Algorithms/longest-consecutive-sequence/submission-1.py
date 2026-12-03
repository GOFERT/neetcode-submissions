class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = 1
        bestcount = 1
        if not nums:
            return 0
        nums = set(nums)
        nums = sorted(nums)
        for x in range(len(nums)-1):
            if nums[x] +1 == nums[x+1]:
                count += 1
            elif nums[x] + 1 != nums[x+1]:
                if count > bestcount:
                    bestcount = count
                count = 1
        if count > bestcount:
            bestcount = count
        return bestcount