class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1] * len(nums)
        suff = [1] * len(nums)

        for x in range(1, len(nums)):
            pref[x] = nums[x-1] * pref[x-1] 

        for x in range(len(nums)-2, -1, -1):
            suff[x] = nums[x+1] * suff[x+1] 
        
        ans = []

        for x in range(len(nums)):
            ans.append(pref[x]*suff[x])
        return ans