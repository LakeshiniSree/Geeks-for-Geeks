from collections import deque, defaultdict

class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # 1. Build the adjacency list
        adj = defaultdict(list)
        for u, v, w in edges:
            adj[u].append((v, w))

        # 2. Track minimum cost to reach each vertex
        min_cost = [float('inf')] * V
        min_cost[src] = 0

        # Queue stores (node, cost_so_far)
        queue = deque([(src, 0)])
        stops = 0

        # 3. Traverse up to k intermediate nodes (k + 1 edges)
        while queue and stops <= k:
            for _ in range(len(queue)):
                curr_node, curr_cost = queue.popleft()

                for neighbor, weight in adj[curr_node]:
                    if curr_cost + weight < min_cost[neighbor]:
                        min_cost[neighbor] = curr_cost + weight
                        queue.append((neighbor, min_cost[neighbor]))

            stops += 1

        return min_cost[dst] if min_cost[dst] != float('inf') else -1
