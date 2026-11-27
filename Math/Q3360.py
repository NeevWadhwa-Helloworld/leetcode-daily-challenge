class Solution:
    def canAliceWin(self, n: int) -> bool:
        t=10
        c=0
        while n >= t:
            n -= t
            t -= 1
            c += 1
        return c % 2 == 1
