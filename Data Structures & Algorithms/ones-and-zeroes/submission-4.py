class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        
        def zerosAndOnes(string):
            zeros = 0
            ones = 0

            for c in string:
                if int(c) == 1:
                    ones += 1
                else:
                    zeros += 1
            
            return [zeros, ones]
        
        nums = {}

        for i in range(len(strs)):
            nums[i] = zerosAndOnes(strs[i])

        
        cache = {}
        def dfs(i, mCount, nCount, subset):
            if i >= len(strs):
                return subset if (mCount >= 0) and (nCount >= 0) else 0

            if (i, mCount, nCount, subset) in cache:
                return cache[(i, mCount, nCount, subset)]

            
            zeros, ones = nums[i]

            skip = dfs(i + 1, mCount, nCount, subset)
            take = 0
            if zeros <= mCount and ones <= nCount:
                take = dfs(i + 1, mCount - zeros, nCount - ones, subset + 1)
            cache[(i, mCount, nCount, subset)] = max(skip, take)

            return cache[(i, mCount, nCount, subset)]
        
        return dfs(0, m, n, 0)