class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        #distinct subsequences of s= t
        #try all subseqeunces, see how many get to t
        #backtracking, either pick a letter or don't pick
        memoize = {}
        def recurse(i, cur):
            if cur == t:
                return 1
            if i >= len(s):
                return 0
            if (i, cur) in memoize:
                return memoize[(i, cur)]
           
                
            memoize[(i, cur)] = recurse(i + 1, cur + s[i]) + recurse(i + 1, cur)
            return memoize[(i, cur)]
        return recurse(0, "")
           


        