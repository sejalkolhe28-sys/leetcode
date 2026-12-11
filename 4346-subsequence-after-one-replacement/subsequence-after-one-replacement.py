class Solution:
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)

        if n > m:
            return False

        prefix = [-1] * (n + 1)
        suffix = [m] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            prefix[i + 1] = j
            j += 1

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        for i in range(n):
            if prefix[i] != -1 or i == 0:
                if suffix[i + 1] != m or i == n - 1:
                    if prefix[i] + 1 < suffix[i + 1]:
                        return True

        return False