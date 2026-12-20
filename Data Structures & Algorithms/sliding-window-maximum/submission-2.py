class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        current = deque()
        result = []
        l = 0
        for r in range(len(nums)):
            if r - l + 1 > k:
                l += 1
            while current and nums[current[-1]] < nums[r]:
                current.pop()    
                
            current.append(r)
            if current[0] < l:
                current.popleft()
            if r - l + 1 == k:
                result.append(nums[current[0]])

        return result