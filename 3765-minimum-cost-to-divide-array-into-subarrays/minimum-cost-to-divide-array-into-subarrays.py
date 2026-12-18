
from collections import deque

class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        p = [0] * (n + 1)
        q = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            q[i + 1] = q[i] + cost[i]

        INF = float('inf')

        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            cur = [INF] * (n + 1)
            hull = deque()

            for i in range(t, n + 1):
                j = i - 1

                if prev[j] != INF:
                    m = -q[j]
                    b = prev[j]

                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = p[i] + k * t

                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        hull.popleft()
                    else:
                        break

                if hull:
                    m, b = hull[0]
                    cur[i] = x * q[i] + m * x + b

            ans = min(ans, cur[n])
            prev = cur

        return ans
