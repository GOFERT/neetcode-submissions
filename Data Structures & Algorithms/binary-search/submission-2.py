class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = -1
        r = len(nums)
        while r - l > 1:
            mid = (r+l) // 2
            if nums[mid] > target:
                r = mid
            elif nums[mid] < target:
                l = mid 
            elif nums[mid] == target:
                return mid
        return -1