class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        max_num = float("-inf")

        print(count)
        max_count = 0

        for num, count in count.items():
            
            if count > max_count:
                max_num = num
                max_count = count
                
            

        return max_num
        