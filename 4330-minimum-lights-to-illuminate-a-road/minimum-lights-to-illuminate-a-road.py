class Solution:
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 1)

        # Mark coverage from existing bulbs
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Find positions already illuminated
        visible = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            visible[i] = active > 0

        # Greedily add bulbs to cover uncovered positions
        ans = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                ans += 1

                pos = min(n - 1, i + 1)
                end = min(n - 1, pos + 1)

                for j in range(i, end + 1):
                    visible[j] = True

                i = end + 1

        return ans