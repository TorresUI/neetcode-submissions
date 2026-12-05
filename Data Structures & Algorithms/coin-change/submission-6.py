class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}

        def dfs(i, total):
            if i >= len(coins):
                return 0 if total == amount else (amount + 1)
            if (i, total) in cache:
                return cache[(i, total)]
            
            skip = dfs(i + 1, total)
            take = amount + 1
            if total + coins[i] <= amount:
                take = 1 + dfs(i, total + coins[i])
            # print(skip, take)
            cache[(i, total)] = min(skip, take)
            return cache[(i, total)]
        
        res = dfs(0, 0)

        return res if res < (amount + 1) else -1

