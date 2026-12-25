class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)

        if n == 0:
            return 0

        leftMax = [0] * n
        rightMax = [0] * n

        leftMax[0] = height[0]
        rightMax[n - 1] = height[n - 1]

        for i in range(1, n):
            leftMax[i] = max(leftMax[i - 1], height[i])

        for i in range(n - 2, -1, -1):
            rightMax[i] = max(rightMax[i + 1], height[i])

        total = 0

        for i in range(n):
            total += min(leftMax[i], rightMax[i]) - height[i]

        return total