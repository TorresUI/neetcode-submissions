class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        #assuming that this is a + / - knapsack problem lol
        stonesTotal = sum(stones)
        target = math.ceil(sum(stones) / 2)
        minMap = {}

        def dfs(i, total):

            if total >= target or i >= len(stones):
                otherPile = (stonesTotal - total)
                #abs difference between both piles is the remainder of the rocks
                return abs(total - otherPile)

            if (i, total) in minMap:
                return minMap[(i, total)]
            
            #compute the minimum weight of the final stone by computing the skip/take of the current index. then return the min.
            skip = dfs(i + 1, total)
            take = dfs(i + 1, total + stones[i])

            minMap[(i, total)] = min(skip, take)
            return minMap[(i, total)]
        
        return dfs(0, 0)
