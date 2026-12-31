class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        #distinct subsequences of s= t
        #try all subseqeunces, see how many get to t
        #backtracking, either pick a letter or don't pick

        #if s[i] = t[j] -> move both up
        #otherwise, just move i up
        #caaat
        #cat
        #c = c
        #a = a
        #a != t -> move up i
        #
        memoize = {}
        def recurse(i, j):
            if j == len(t):
                return 1
            if i == len(s):
                return 0
            if (i, j) in memoize:
                return memoize[(i, j)]
            memoize[(i, j)] = recurse(i + 1, j)
            if s[i] == t[j]:
                memoize[(i, j)] += recurse(i + 1, j + 1)
            return memoize[(i, j)]
        return recurse(0, 0)
            



            


        