class Solution:
    def uniquePaths(self, m: int, n: int) -> int:


        memoize = []
        for i in range(m):
            l = []
            for j in range(n):
                l.append(float('-inf'))
            memoize.append(l)
        def recurse(i, j):
            if i >= m or j >= n :
                return 0
       
            if i == m - 1 and j == n - 1:
                return 1
            
            if memoize[i][j] != float('-inf'):
                return memoize[i][j]
        

            memoize[i][j] =  recurse(i + 1, j) + recurse(i, j + 1)
            return memoize[i][j]
        return recurse(0, 0)
