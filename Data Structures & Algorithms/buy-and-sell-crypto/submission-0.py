class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        #cheapest price so far
        low = float('inf')

        #go thouhg each days price in order. 
        # if u find a cheaprer day buy it and remeber it
        # if not see potentially what itd make today. and if that is thebiggest price you would keep it - max value --> return that best value

        for price in prices:
            if price < low:
                low = price

            else:
                best = max(best, price - low)
        
        return best


