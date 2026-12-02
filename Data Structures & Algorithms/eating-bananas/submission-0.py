class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l, r = 1, max(piles)

        while l <= r:
            m = (l+r)//2
            if m == 0: m = 1

            j = 0

            for p in piles:
                j += math.ceil(p / m)

            if j <= h:
                res = m
                r = m - 1
            else:
                l = m + 1

        return l