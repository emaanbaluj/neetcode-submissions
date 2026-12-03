class Solution:
    def rob(self, nums: List[int]) -> int:

        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])

        dp = [0] * len(nums)

        dp[0], dp[1] = nums[0], max(nums[0], nums[1])

        for i in range(2, len(nums)):
            # We either skip or rob house at i
            # dp[i] = dp[i-1]: We skip this house, so best total stays whatever it was for the previous house
            # dp[i] = dp[i-2] + nums[i]: We rob this house and include this as the best total from the previous two houses back
        
            dp[i] =  max(dp[i-1], nums[i] + dp[i-2])


        return dp[-1]


        