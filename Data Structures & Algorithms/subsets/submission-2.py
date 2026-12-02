class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []        # final list of all subsets
        subset = []     # the subset we're currently building

        def dfs(index):
            # Base case: we've considered all positions
            if index == len(nums):
                # Save a snapshot of the current subset
                res.append(subset.copy())
                return

            # 1) Choose to include nums[index]
            subset.append(nums[index])   # do
            dfs(index + 1)               # explore
            subset.pop()                 # undo (backtrack)

            # 2) Choose to exclude nums[index]
            dfs(index + 1)

        dfs(0)  # start at the first index
        return res
