class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        
        nums = [1] + nums + [1]
        n = len(nums)
        memoize = []
        for i in range(n):
            list1 = [-1] * n
            memoize.append(list1)
        def dp(left, right):


            if left >= right - 1:
                return 0
            if memoize[left][right] != -1:
                return memoize[left][right]
            memoize[left][right] =  max(
                dp(left, index) + dp(index, right) + nums[left] * nums[index] * nums[right]
                for index in range(left + 1, right)
            )
            return memoize[left][right]
        
        return dp(0, n - 1)
