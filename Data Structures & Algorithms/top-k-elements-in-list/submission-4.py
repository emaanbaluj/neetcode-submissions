class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}
        freq = [[] for i in range(len(nums) +1 )]
        

        for num in nums:
            count_map[num] = count_map.get(num, 0) + 1

        for num , cnt in count_map.items():
            freq[cnt].append(num)


        res = []

        print(freq)


        for i in range(len(freq)-1, 0, -1):


            for num in freq[i]:
                res.append(num)
                k-=1
                
            if k == 0:
                return res

            



        


        






        