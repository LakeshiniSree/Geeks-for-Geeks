import sys

# Increase recursion depth for large graphs (up to n = 20,000)
sys.setrecursionlimit(10**5)


class Solution:

    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev_adj = [[] for _ in range(n + 1)]

        for u, v in gates:
            adj[u].append(v)
            rev_adj[v].append(u)

        def dfs(node: int, graph: list[list[int]], visited: list[bool]) -> None:
            visited[node] = True
            for neighbor in graph[node]:
                if not visited[neighbor]:
                    dfs(neighbor, graph, visited)

        # Step 1: Find the last finished vertex in the transpose graph
        visited = [False] * (n + 1)
        candidate = -1
        for i in range(1, n + 1):
            if not visited[i]:
                dfs(i, rev_adj, visited)
                candidate = i

        # Step 2: Verify that candidate can reach all rooms in the transpose graph
        visited = [False] * (n + 1)
        dfs(candidate, rev_adj, visited)
        if sum(visited[1:]) < n:
            return 0

        # Step 3: Count all rooms reachable from candidate in the original graph
        visited = [False] * (n + 1)
        dfs(candidate, adj, visited)
        return sum(visited[1:])
