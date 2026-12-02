class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        # [1,2,3]
        # [0,1,2]
        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            subset.append(nums[i])

            print("Calling dfs at index:", i+1, "Subset:", subset, "Res:", res)
            dfs(i+1)

            subset.pop()
            print("Calling dfs at index:", i+1, "Subset:", subset, "Res:", res)
            dfs(i+1)

        dfs(0)
        return res

            









        