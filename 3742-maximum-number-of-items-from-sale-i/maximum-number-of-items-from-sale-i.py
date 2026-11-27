
class Solution:
    def maximumSaleItems(self, items, budget):
        n = len(items)
        NEG = -10**9

        dp = [NEG] * (budget + 1)
        dp[0] = 0

        for i in range(n):
            factor, price = items[i]

            # Count free copies provided by this item.
            bonus = 0
            for j in range(n):
                if i != j and items[j][0] % factor == 0:
                    bonus += 1

            prev = dp[:]
            curr = dp[:]

            for b in range(price, budget + 1):

                # Buy another copy of an already purchased item.
                if curr[b - price] != NEG:
                    curr[b] = max(
                        curr[b],
                        curr[b - price] + 1
                    )

                # Buy the first copy of this item type.
                if prev[b - price] != NEG:
                    curr[b] = max(
                        curr[b],
                        prev[b - price] + 1 + bonus
                    )

            dp = curr

        return max(dp)
