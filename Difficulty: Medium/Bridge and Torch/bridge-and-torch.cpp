class Solution {
  public:
    int minTime(vector<int>& times) {
        sort(times.begin(), times.end());

        int n = times.size();

        if (n == 1) return times[0];
        if (n == 2) return times[1];
        if (n == 3) return times[0] + times[1] + times[2];

        long long ans = 0;

        while (n > 3) {
            int a = times[0];
            int b = times[1];
            int y = times[n - 2];
            int z = times[n - 1];

            long long strategy1 = a + 2LL * b + z;
            long long strategy2 = 2LL * a + y + z;

            ans += min(strategy1, strategy2);
            n -= 2;
        }

        if (n == 3)
            ans += times[0] + times[1] + times[2];
        else if (n == 2)
            ans += times[1];
        else if (n == 1)
            ans += times[0];

        return ans;
    }
};