class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        lth=len(adj)
        rev=[[] for _ in range(lth)]
        for cur in range(lth):
            for nxt in adj[cur]:
                rev[nxt].append(cur)
        from functools import cache
        @cache
        def dfs(cur):
            nonlocal rev
            ret=set([cur])
            for nxt in rev[cur]:
                ret|=dfs(nxt)
            return ret
        ret=[None]*lth
        for cur in range(lth):
            ret[cur]=sorted(dfs(cur)-{cur})
        return ret