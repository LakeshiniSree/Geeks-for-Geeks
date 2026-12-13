class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        from collections import defaultdict
        ino=defaultdict(int)
        for _,v in enumerate(adj):
            if not v:
                continue
            ino[v[0]]+=1
        lth=len(adj)
        st=set([*range(lth)])
        q=[u for u in range(lth) if ino[u]==0]
        while q:
            u=q.pop()
            st-={u}
            for v in adj[u]:
                ino[v]-=1
                if ino[v]==0:
                    q.append(v)
        if len(st)==0:
            return -1
        seen=set()
        def dfs(u):
            nonlocal adj,seen
            if u in seen:
                return 0
            seen.add(u)
            return dfs(adj[u][0])+1
        ret=0
        for u in st:
            ret=max(ret,dfs(u))
        return ret