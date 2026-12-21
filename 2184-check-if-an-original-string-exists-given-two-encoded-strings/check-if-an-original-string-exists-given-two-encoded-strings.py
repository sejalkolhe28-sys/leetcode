
class Solution:
    def possiblyEquals(self, s1, s2):
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            if i == n and j == m:
                return diff == 0

            memo[(i, j, diff)] = False

            # Read numbers from s1
            if i < n and s1[i].isdigit():
                num = 0
                for p in range(i, min(i + 3, n)):
                    if not s1[p].isdigit():
                        break
                    num = num * 10 + int(s1[p])

                    if dfs(p + 1, j, diff + num):
                        memo[(i, j, diff)] = True
                        return True

            # Read numbers from s2
            if j < m and s2[j].isdigit():
                num = 0
                for p in range(j, min(j + 3, m)):
                    if not s2[p].isdigit():
                        break
                    num = num * 10 + int(s2[p])

                    if dfs(i, p + 1, diff - num):
                        memo[(i, j, diff)] = True
                        return True

            # Consume unmatched letters
            if diff > 0 and j < m and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    memo[(i, j, diff)] = True
                    return True

            if diff < 0 and i < n and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    memo[(i, j, diff)] = True
                    return True

            # Match letters
            if diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        if dfs(i + 1, j + 1, 0):
                            memo[(i, j, diff)] = True
                            return True

            return False

        return dfs(0, 0, 0)
