class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        n=len(adj)
        color=[None]*n

        def solve(node,c):
            if color[node] is not None:
                return color[node]==c
            color[node]=c
            res=True
            for ne in adj[node]:
                if not solve(ne, 'B' if c == 'R' else 'R'):
                    return False
            return True
        for i in range(n):                     
            if color[i] is None and not solve(i, 'R'):
                return False
        return True