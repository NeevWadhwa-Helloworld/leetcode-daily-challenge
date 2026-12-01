import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc = math.lcm(a, b), math.lcm(a, c), math.lcm(b, c)
        abc = math.lcm(a, b, c)

        low, high = 1, min(a, b, c) * n
        while low < high:
            mid = (low + high) // 2
            count = (mid // a + mid // b + mid // c) - (mid // ab + mid // ac + mid // bc) + mid // abc
            if count < n:
                low = mid + 1
            else:
                high = mid
        return low
