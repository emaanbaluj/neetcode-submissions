from typing import List

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()           # 1. Sort first
        res = []

        def dfs(i, subset):
            if i == len(nums):
                if subset not in res:      # still checks, but safe now
                    res.append(subset[:])
                return

            subset.append(nums[i])         # choose nums[i]
            dfs(i + 1, subset)
            subset.pop()                   # undo with pop(), not remove()

            dfs(i + 1, subset)             # skip nums[i]

        dfs(0, [])
        return res
