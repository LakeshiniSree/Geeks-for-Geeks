class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
           from itertools import chain
           # Using topological sorting. If there is a cycle
           # it won't sort/remove all the vertices
           n = len(adj)
           indegree = [0] * n
           for u in chain.from_iterable(adj):
               indegree[u] += 1
           s = [u for u in range(n) if indegree[u] == 0]
           removed_count = 0
           while s:
               u = s.pop()
               removed_count += 1
               for v in adj[u]:
                   indegree[v] -= 1
                   if indegree[v] == 0:
                       s.append(v)
           return removed_count < n