class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        x,y =0,prices[0]
        i = 1
        n = len(prices)
        s = 0


        while i<n:
            if prices[0]<prices[1]:
                y = prices[0]
                break
            if prices[i]<= prices[i-1]:
                y = prices[i]
                
                
            else:
                break

            i+=1
            
        if i == n:
            return 0
        


        while i<n:
            

            if prices[i]>=prices[i-1] and (i==n-1 or prices[i]>prices[i+1]):

                x = prices[i]-y
                s += x
                i += 1
                while i<n and prices[i]<=prices[i-1]:
                    y = prices[i]
                    i+=1

            else:
                i+=1
                
                
            

            


        return s
            
        