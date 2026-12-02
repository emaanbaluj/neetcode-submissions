class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0 
        for i in range(len(nums)):
            if nums[i] - 1 not in nums:
                k = 0
                while nums[i] + k in nums:
                    k+=1
                longest = max(k,longest)
        return longest
                


        