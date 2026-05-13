class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        min_k = 0

        while left <= right:
            time_taken = 0
            k = (left+right)//2
            print(k)

            for pile in piles:
                time_taken += int(pile/k) + (pile%k > 0)

            if time_taken > h:
                left = k + 1
            else:
                min_k = k
                right = k - 1
            
        return min_k
