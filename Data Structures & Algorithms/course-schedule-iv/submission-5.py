class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        #create adjlist
        adjList = defaultdict(list)
        topSort = defaultdict(set)

        for a, b in prerequisites:
            adjList[a].append(b)
        
        #go through queries and take the source as well as the target and visited set.
        visit = set()

        def dfs(crs):
            currSet = set()
            #visit its neighbors
            for n in adjList[crs]:
                if n in topSort:
                    currSet = currSet.union(topSort[n])
                else:
                    currSet = currSet.union(dfs(n))
                currSet.add(n)
            topSort[crs] = currSet
            return topSort[crs]


        for n in range(numCourses):
            if n not in topSort:
                topSort[n] = dfs(n)
        res = []
        for u, v in queries:
            res.append(v in topSort[u])
        return res
        
