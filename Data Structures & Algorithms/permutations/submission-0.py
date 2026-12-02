class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(permutation):
   
            if (len(permutation) >= len(nums)):
                print("Valid Permutation Found, Appending:", permutation, "to Result:", result)
                result.append(permutation.copy())
                print("Result After Appending Valid Permutation:", result)
                return

           
            
            
            
            for num in nums:
                print("DFS on Num:", num, "on Permuation:", permutation)
                if num in permutation:
                    continue
                print("Appending Num:",num,"to Permutation", permutation)
                permutation.append(num)
                dfs(permutation)
                permutation.pop()
                
                
                
                    

        dfs([])

        return result

    
        
        