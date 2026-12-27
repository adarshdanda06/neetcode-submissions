class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #we want the max profit
        #state: bought or sell
        #if bought -> sell, or skip
        #if sell -> buy or skip 
        #want maximum value at the end
        maxProfit  = 0 

        memoize = {}
        def recurse(i, state):
            if i == len(prices):
                return 0
            
            if (i, state) in memoize:
                return memoize[(i, state)]
            

            if state == 'sell':
                memoize[(i, state)] = max(-1 * prices[i] + recurse(i + 1, 'buy'), recurse(i+1, 'sell'))
            
            elif state == 'buy':
                memoize[(i, state)] =  max(prices[i] + recurse(i + 1, 'sell'), recurse(i + 1, 'buy'))
            
            return memoize[(i, state)]

        return recurse(0, 'sell')
        
