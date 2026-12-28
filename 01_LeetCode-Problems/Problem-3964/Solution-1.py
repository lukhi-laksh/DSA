"""
Minimum Lights to Illuminate a Road

"""
class Solution(object):
    def minLights(self, lights):

        n = len(lights)
        res = 0
        coverage = [0] * (n + 2)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i]) + 1
                coverage[left] += 1
                coverage[right] -= 1

        active = 0
        for i in range(n):
            active += coverage[i]

            if active == 0:
                if i + 1 < n and lights[i + 1] == 0:
                    active += 1
                    coverage[i + 3] -= 1

                res += 1

        return res

"""
Time Complexity: O(n)
Space Complexity: O(n)

"""