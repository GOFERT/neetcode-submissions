class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        seen = {}
        for j, num, in enumerate(nums):
            complete = target - num
            if complete in seen:
                return [seen[complete], j]
            seen[num] = j
        return []