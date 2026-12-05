class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        mem = {}
        
        def dfs(i, currSum):
            if i == len(nums) and currSum == target:
                return 1
            
            if i == len(nums):
                return 0
            
            if (i, currSum) in mem:
                return mem[(i, currSum)]
            
            add = dfs(i + 1, currSum + nums[i])
            sub = dfs(i + 1, currSum - nums[i])
            mem[(i, currSum)] = add + sub

            return mem[(i, currSum)]
        
        return dfs(0, 0)