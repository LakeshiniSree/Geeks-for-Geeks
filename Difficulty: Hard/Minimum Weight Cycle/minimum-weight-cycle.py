class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
           from heapq import heappop, heappush
           n = len(adj)
           MAX_COST = 100 * 100

           def dijkstra(src, dest):
               excluded_vertices = [src, dest]
               dists = [MAX_COST] * n
               dists[src] = 0
               h = [(0, src)]
               while h:
                   dist_u, u = heappop(h)
                   if u == dest:
                       return dist_u
                   if dist_u > dists[u]:
                       continue
                   u_excluded = u in excluded_vertices
                   for v, w in adj[u]:
                       if u_excluded and v in excluded_vertices:
                           continue
                       dist_v = dist_u + w
                       if dist_v < dists[v]:
                           dists[v] = dist_v
                           heappush(h, (dist_v, v))
               return MAX_COST

           min_cycle = MAX_COST
           for u, out in enumerate(adj):
               for v, w in out:
                   if v > u:
                       min_cycle = min(min_cycle, dijkstra(u, v) + w)
           return min_cycle