class Solution:
    def firstMatchingIndex(self, s):
        n = len(s)

        for i in range(n):
            if s[i] == s[n - 1 - i]:
                return i

        return -1