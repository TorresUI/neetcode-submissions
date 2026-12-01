class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjList = {c: set() for w in words for c in w}   # fixes #4: every letter, with a set (#2)

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            if w1[:minLen] == w2[:minLen] and len(w1) > len(w2):
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adjList[w1[j]].add(w2[j])
                    break                                # fixes #1: only the first difference counts

        visit, path, res = set(), set(), []

        def dfs(c):
            if c in path:
                return False
            if c in visit:
                return True
            visit.add(c)
            path.add(c)
            for nei in adjList[c]:
                if not dfs(nei):                         # fixes #3: pass cycles up
                    return False
            path.remove(c)
            res.append(c)
            return True

        for c in adjList:
            if not dfs(c):
                return ""
        return "".join(reversed(res))