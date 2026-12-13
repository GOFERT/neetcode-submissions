class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        vse = list(zip(position, speed))
        vse = sorted(vse, key=lambda x: x[0])
        stack = []
        n = len(vse)
        for i in range(n-1, -1, -1):
            time = (target - vse[i][0]) / vse[i][1]
            if stack and stack[-1] >= time:
                continue
            else:
                stack.append(time)
        return len(stack)
            