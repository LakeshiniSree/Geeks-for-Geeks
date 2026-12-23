class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        from collections import deque
        dq=deque()
        for n in arr:
            if not dq or n>=dq[0]:
                dq.appendleft(n)
            else:
                dq.append(n)
        return dq