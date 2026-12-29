class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        best = right

        while left <= right:
            mid = (left + right) // 2
            hours = 0

            for pile in piles:
                hours = hours + math.ceil(pile/mid)

            if hours <= h:
                best = mid
                right = mid - 1
            else:
                left = mid + 1

        return best
