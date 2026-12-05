class Solution:
    def maxRotateFunction(self, nums: list[int]) -> int:
        asum = 0
        F = 0
        n = len(nums)
        for i in range(n):
            asum += nums[i]
            F += i * nums[i]

        res = F

        for i in range(1, n):
            F += asum - n * nums[n-i]
            res = max(F, res)

        return res