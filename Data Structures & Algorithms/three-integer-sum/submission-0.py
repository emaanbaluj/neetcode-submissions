class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        l, r = 0, len(nums)
        nums.sort()
        res = []
        
            
        for i in range(len(nums)):
            print("I:", i)
            l, r = i+1, len(nums) -1
            
            while l<=r:
                
                if nums[i] + nums[l] + nums[r] == 0 and l != r and [nums[i], nums[l], nums[r]] not in res:
                    print("Found:", [nums[i], nums[l], nums[r]])
                    res.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                elif nums[i] + nums[l] + nums[r] > 0:
                    
                    r-=1
                else:
                    l+=1

        return res



        
         




                

                

        