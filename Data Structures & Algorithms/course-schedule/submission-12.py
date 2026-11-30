class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #first make an adjacency list

        adjList = defaultdict(list)
        for a, b in prerequisites:
            adjList[a].append(b)
        
        #initialize visit and path sets
        visit = set()
        def dfs(crs, path):
            if crs in path:
                return False
            
            if crs in visit:
                return True
            
            #otherwise its a new crs process it and then check its neighbors
            visit.add(crs)
            pathCopy = path.copy()
            pathCopy.add(crs)

            for n in adjList[crs]:
                if not dfs(n, pathCopy):
                    return False
            return True
            


        for i in range(numCourses):
            path = set()
            if not dfs(i, path):
                return False
        return True