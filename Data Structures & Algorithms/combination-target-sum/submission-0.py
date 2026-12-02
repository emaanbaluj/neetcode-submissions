class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []
        

        def dfs(index,current, running_sum):
            print("Result:", current)
            print("Current:", current)
            print("Running Sum:", running_sum)
            print("Index:", index)
            if running_sum == target:
                print("Sum of Current", current, "Equals Target", target)
                res.append(current.copy())
                print("Result After Appending Current:", res)
                return
            if index >= len(nums) or running_sum > target:
                return
            
            current.append(nums[index])

            dfs(index, current,running_sum + nums[index])

            current.pop()

            

            dfs(index+1,current,running_sum)


            


            
        dfs(0,[],0)

        return res




             

            # Not Include Index

            


            
           

        



        


            
        