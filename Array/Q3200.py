class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
        i = 0
        rows1 = 0
        rows2 = 0
        r, b = red, blue
        while r or b:
            i += 1
            if i % 2 == 0:
                if b >= i:
                    b = b - i
                else:
                    break
            else:
                if r >= i:
                    r = r - i
                else:
                    break
            rows1 += 1

        i = 0
        r, b = red, blue
        while r or b:
            i += 1
            if i % 2 == 0:
                if r >= i:
                    r = r - i
                else:
                    break
            else:
                if b >= i:
                    b = b - i
                else:
                    break
            rows2 += 1

        return max(rows1, rows2)
