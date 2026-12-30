class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = -1
        r = len(nums)
        while r - l > 1:
            mid = (r+l) // 2
            if nums[mid] > nums[-1]:
                l = mid
            elif nums[mid] <= nums[-1]:
                r = mid
        return nums[r]