class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # Brute Force
        # Time = O(N^2)
        # Space = O(1)
        # N = len(nums)
        # for i in range(N):
        #     for j in range(i+1, N):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        

        # Hashmap
        # Time = O(N)
        # Space = O(N)
        hm = {}
        for i,n in enumerate(nums):
            diff = target - nums[i]
            if diff in hm:
                return [hm[diff], i]
            hm[n] = i
        
        