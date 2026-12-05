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
        def dfs(i, mCount, nCount):
            if i >= len(strs):
                return 0

            if (i, mCount, nCount) in cache:
                return cache[(i, mCount, nCount)]

            
            zeros, ones = nums[i]

            skip = dfs(i + 1, mCount, nCount)
            take = 0
            if zeros <= mCount and ones <= nCount:
                take = 1 + dfs(i + 1, mCount - zeros, nCount - ones)
            cache[(i, mCount, nCount)] = max(skip, take)

            return cache[(i, mCount, nCount)]
        
        return dfs(0, m, n)