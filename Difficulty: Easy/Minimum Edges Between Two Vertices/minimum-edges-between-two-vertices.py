class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
            from collections import deque

            if u == v:
                return 0
            n = len(adj)
            visited = [False] * n
            visited[u] = True
            q = deque([u])
            for steps in range(1, n):
                for _ in range(len(q)):
                    a = q.popleft()
                    for b in adj[a]:
                        if visited[b]:
                            continue
                        visited[b] = True
                        if b == v:
                            return steps
                        q.append(b)
            return -1