class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(i, total):
            if i >= len(coins):
                return 1 if total == amount else 0
            
            if (i, total) in cache:
                return cache[(i, total)]

            if total == amount:
                return 1
            
            if total > amount:
                return 0

            #take and skip
            skip = dfs(i + 1, total)
            take = dfs(i, total + coins[i])

            
            cache[(i, total)] = skip + take
            return cache[(i, total)]
        
        return dfs(0, 0)