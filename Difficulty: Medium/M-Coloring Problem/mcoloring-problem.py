class Solution:
    def graphColoring(self, adj, m):
           n = len(adj)
           colors = [-1] * n

           def dfs(u: int) -> bool:
               if u == n:
                   return True
               for color in range(m):
                   colors[u] = color
                   if all(colors[v] != color for v in adj[u]) and dfs(u + 1):
                       return True
                   colors[u] = -1
               return False

           return all(colors[u] != -1 or len(adj[u]) == 0 or dfs(u) for u in range(n))