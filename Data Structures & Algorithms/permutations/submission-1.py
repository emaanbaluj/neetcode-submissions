class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(perm):
            # Check if permutation is max capacity
            if len(perm) == len(nums):
                result.append(perm.copy())
                return
                
            
            for num in nums:
                if num in perm:
                    continue
                perm.append(num)
                dfs(perm)
                perm.pop()
                
        dfs([])


        return result

    
        
        