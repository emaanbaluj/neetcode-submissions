class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        L = 0
        window = [nums[L]]

        for R in range(1,len(nums)):
            

            if R - L > k:
                
                window.remove(nums[L])
                L+=1
            
            if nums[R] in window:
                return True
            
            window.append(nums[R])
        return False

            
            

                
            
        