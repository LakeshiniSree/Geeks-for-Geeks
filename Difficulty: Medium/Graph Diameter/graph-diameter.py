class Solution:
    def diameter(self, adj: list) -> int:
        def dfs(cur=0,prv=None):
            nonlocal adj
            mx=0
            v=cur
            for nxt in adj[cur]:
                if nxt==prv:
                    continue
                tmp=dfs(nxt,cur)
                if tmp[0]+1>mx:
                    mx=tmp[0]+1
                    v=tmp[1]
            return mx,v
        _,tmp=dfs()
        return dfs(tmp)[0]