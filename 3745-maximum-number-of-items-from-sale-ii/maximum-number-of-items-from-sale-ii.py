
class Solution:
    def maximumSaleItems(self, items, budget):
        n = len(items)

        freq = [0] * (n + 1)
        min_price = float('inf')

        for factor, price in items:
            freq[factor] += 1
            min_price = min(min_price, price)

        divisible = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                divisible[i] += freq[j]

        deals = []

        for factor, price in items:
            gain = divisible[factor] - 1
            if gain > 0:
                deals.append((price, gain))

        deals.sort()

        ans = 0

        for price, gain in deals:
            if price > 2 * min_price:
                break

            count = min(gain, budget // price)

            ans += 2 * count
            budget -= count * price

        ans += budget // min_price

        return ans
