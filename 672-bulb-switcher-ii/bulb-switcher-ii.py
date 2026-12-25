
class Solution:
    def flipLights(self, n, presses):
        n = min(n, 6)

        seen = set()

        for mask in range(16):
            b1 = (mask >> 0) & 1
            b2 = (mask >> 1) & 1
            b3 = (mask >> 2) & 1
            b4 = (mask >> 3) & 1

            count = b1 + b2 + b3 + b4

            if count <= presses and (presses - count) % 2 == 0:
                state = []

                for i in range(1, n + 1):
                    bulb = 1

                    if b1:
                        bulb ^= 1
                    if b2 and i % 2 == 0:
                        bulb ^= 1
                    if b3 and i % 2 == 1:
                        bulb ^= 1
                    if b4 and i % 3 == 1:
                        bulb ^= 1

                    state.append(bulb)

                seen.add(tuple(state))

        return len(seen)
