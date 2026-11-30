class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        mod = 10**9 + 7
        n = len(adj)
        dp = [-1] * n

        def solve(u):
            if u == v:
                return 1

            if dp[u] != -1:
                return dp[u]

            res = 0
            for it in adj[u]:
                res = (res + solve(it)) % mod

            dp[u] = res
            return dp[u]

        return solve(u)