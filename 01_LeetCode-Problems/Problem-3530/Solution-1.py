"""
Maximum Profit from Valid Topological Order in DAG

"""
import xrange
class Solution(object):
    def maxProfit(self, n, edges, score):

        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        N = 1 << n

        dp = [-1] * N
        dp[0] = 0

        for mask in xrange(N):

            if dp[mask] == -1:
                continue

            pos = bin(mask).count('1') + 1

            for i in xrange(n):

                bit = 1 << i

                if mask & bit:
                    continue

                if (mask & pre[i]) != pre[i]:
                    continue

                new_mask = mask | bit

                profit = dp[mask] + score[i] * pos

                dp[new_mask] = max(dp[new_mask], profit)

        return dp[N - 1]

"""
Time Complexity: O(n²)
Space Complexity: O(n)

"""