class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []        # final list of all subsets
        subset = []     # the subset we're currently building

        def dfs(index):
            if index >= len(nums):
                res.append(subset.copy())
                return

            # Include Number
            subset.append(nums[index])
            dfs(index+1)

            # Do Not Include Number
            subset.pop()
            dfs(index+1)
            
        dfs(0)
        return res

        

            