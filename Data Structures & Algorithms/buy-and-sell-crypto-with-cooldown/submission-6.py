class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #return max profit
        #after selling: must skip a day
        memoize = {}

        def recurse(i, val):
            if (i, val) in memoize:
                return memoize[(i, val)]
            if i >= len(prices):
                return 0
            
            if val == 'buying':
                memoize[(i, val)] = max((-1 * prices[i] + recurse(i + 1, 'selling')), recurse(i + 1, 'buying'))
            elif val == 'selling':
                memoize[(i, val)] = max(prices[i] + recurse(i + 2, 'buying'), recurse(i + 1, 'selling'))

            return memoize[(i, val)]
        return recurse(0, 'buying')
