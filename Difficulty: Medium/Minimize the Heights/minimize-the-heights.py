class Solution:
    def getMinDiff(self, arr, k):

        n = len(arr)

        if n == 1:
            return 0

        arr.sort()

        diff = arr[-1] - arr[0]

        for i in range(n - 1):

            # Skip if decreasing makes negative
            if arr[i + 1] - k < 0:
                continue

            lower = min(arr[0] + k, arr[i + 1] - k)

            upper = max(arr[-1] - k, arr[i] + k)

            diff = min(diff, upper - lower)

        return diff