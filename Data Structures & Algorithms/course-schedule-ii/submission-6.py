class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #create adj list
        adjList = defaultdict(list)
        for a, b in prerequisites:
            adjList[a].append(b)

        visit = set()
        res = []

        def dfs(i, path):
            if i in path:
                return False
            if i in visit:
                return True
            
            #now process the current node in both sets
            path.add(i)
            visit.add(i)

            #check all of its neighbors:
            #if one of the neihbors returns false then return false
            #if the neighbors return true continue and then once all neighbors are explored we can add the current to the result list.
            for n in adjList[i]:
                if not dfs(n, path):
                    return False
            path.remove(i)
            res.append(i)
            return True

        for i in range(numCourses):
            path = set()
            if not dfs(i, path):
                return []
        return res
        
