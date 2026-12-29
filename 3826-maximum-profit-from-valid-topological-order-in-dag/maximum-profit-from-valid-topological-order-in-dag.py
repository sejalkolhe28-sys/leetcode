class Solution:
    def maxProfit(self, n, edges, score):
        prereq = [0] * n

        for u, v in edges:
            prereq[v] |= (1 << u)

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            pos = bin(mask).count("1") + 1

            for i in range(n):
                bit = 1 << i

                if mask & bit == 0 and (prereq[i] & mask) == prereq[i]:
                    new_mask = mask | bit
                    profit = dp[mask] + score[i] * pos

                    if profit > dp[new_mask]:
                        dp[new_mask] = profit

        return dp[-1]