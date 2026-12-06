class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        res = list()
        ind = set()
        for i in range(n):
            if i in ind:
                continue
            l = i + 1
            r = n-1
            while l < r:
                if nums[i] + nums[r] + nums[l] > 0:
                    r -= 1
                elif nums[i] + nums[r] + nums[l] < 0:
                    l += 1
                elif nums[i] + nums[r] + nums[l] == 0:
                    triplet = (nums[i], nums[l], nums[r])
                    if triplet not in ind:
                        res.append([nums[i], nums[l], nums[r]])
                        ind.add(triplet)
                    l += 1
                    r -= 1

        return res