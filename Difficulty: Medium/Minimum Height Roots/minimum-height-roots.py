class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
            n = len(adj)
            indegree = [0] * n
            for u in range(n):
                for v in adj[u]:
                    indegree[v] += 1
            q = deque([u for u in range(n) if indegree[u] <= 1])
            remaining_count = n
            while remaining_count > 2:
                remaining_count -= len(q)
                for _ in range(len(q)):
                    u = q.popleft()
                    for v in adj[u]:
                        indegree[v] -= 1
                        if indegree[v] == 1:
                            q.append(v)
            return list(q)

