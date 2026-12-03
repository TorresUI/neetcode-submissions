class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        rightMid = len(piles) // 2
        leftMid = rightMid - 1
        
        while leftMid > 0 and rightMid < len(piles):
            newRight = piles[rightMid + 1] + piles[leftMid]
            newLeft = piles[leftMid - 1] + piles[rightMid]

            piles[rightMid + 1] = newRight
            piles[leftMid - 1] = newLeft

            rightMid += 1
            leftMid -= 1
        
        #alice picks the maximum of the two ends
        alice = max(piles[0], piles[-1])
        bob = min(piles[0], piles[-1])
        return alice > bob