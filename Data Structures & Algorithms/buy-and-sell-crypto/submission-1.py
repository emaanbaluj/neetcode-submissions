class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        maxProfit = 0

    
        for j in range(1,len(prices)):
            print("i:", i, "j:", j)
            print("prices[i]:", prices[i], "prices[j]:", prices[j])
            if prices[i] > prices[j]:
                print("prices[i] exceeds prices[j]")
                i = j
            maxProfit = max(maxProfit, prices[j] -prices[i] )

        return maxProfit
                    
                
            

            
                