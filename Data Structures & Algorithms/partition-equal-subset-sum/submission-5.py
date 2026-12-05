class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target = sum(nums) / 2
        cache = {}
        def dfs(i, total):
            if total == target:
                return True
            if i >= len(nums):
                return False
            if (i, total) in cache:
                return cache[(i, total)]
            
            skip = dfs(i + 1, total)
            include = dfs(i + 1, total + nums[i])
            cache[(i, total)] = skip or include

            return cache[(i, total)]
        
        return dfs(0, 0)