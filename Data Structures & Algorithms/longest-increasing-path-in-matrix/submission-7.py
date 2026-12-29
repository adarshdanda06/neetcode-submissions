class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        #up down left right
        
        #want to return max length
        #brute force would be test all paths, see which path gets longest number
        #stricly increasing so will never touch self again
        n = len(matrix)
        m = len(matrix[0])
        memoize = {}
        def dfs(i, j):
            if i > (n) or i < 0 or j < 0 or j > m:
                return 0

            if (i, j) in memoize:
                return memoize[(i, j)]
            
            best = 1
            direction = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            new_b = 0
            for hor, ver in direction:
                nh = i + hor
                nv = j + ver
                if nh < n and nh >= 0 and nv < m and nv >= 0:
                    if matrix[i][j] < matrix[nh][nv]:
                        new_b = max(new_b, dfs(nh, nv))
            best = 1 + new_b
            memoize[(i, j)] = best
            return best
        
        for i in range(n):
            for j in range(m):
                dfs(i, j)
        return max(memoize.values())
                
            



        