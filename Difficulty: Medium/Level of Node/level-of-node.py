class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
            s = [(0, -1, 0)]
            while s:
                u, parent_u, depth = s.pop()
                if u == x:
                    return depth
                s.extend((v, u, depth + 1) for v in adj[u] if v != parent_u)
            return -1