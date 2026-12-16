from collections import Counter


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        count = Counter(hand)
        for x in sorted(count):
            c = count[x]
            if c == 0:
                continue
            for y in range(x, x + groupSize):
                if count[y] < c:
                    return False
                count[y] -= c
        return True
