import heapq

class Solution:
    def shortestPath(self, adj, src, dest):

        n = len(adj)

        # Dijkstra from source
        def dijkstra(start):
            dist = [float('inf')] * (n + 1)
            dist[start] = 0

            pq = [(0, start)]

            while pq:
                d, u = heapq.heappop(pq)

                if d != dist[u]:
                    continue

                for v, w in adj[u - 1]:
                    nd = d + w

                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            return dist

        # Shortest distances from source and destination
        ds = dijkstra(src)
        if ds[dest] == float('inf'):
            return [-1]

        dd = dijkstra(dest)

        # Reconstruct lexicographically smallest shortest path
        ans = [src]
        u = src

        while u != dest:

            candidates = []

            for v, w in adj[u - 1]:
                if ds[u] + w + dd[v] == ds[dest]:
                    candidates.append(v)

            if not candidates:
                return [-1]

            v = min(candidates)

            ans.append(v)
            u = v

        return ans