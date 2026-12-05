class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        #maximum will be cost[i] * len(days)
        maxVal = costs[0] * len(days) + 1
        maxDay = max(days)
        cache = {}
        def dfs(i):
            #take each option. compute how far index goes and recursively call then take the min
            if i >= len(days):
                return 0
            
            if i in cache:
                return cache[i]
            
            #otherwise process all 3 options
            dayArray = [1, 7, 30]
            options = []
            for j in range(len(costs)):
                coveredDays = days[i] + dayArray[j]
                k = i
                while k < len(days) and coveredDays > days[k]:
                    k += 1
                options.append(costs[j] + dfs(k))

            #take the min of options
            cache[i] = min(options)
            return cache[i]
        
        return dfs(0)

                

                



        
        return dfs(0, 0)

