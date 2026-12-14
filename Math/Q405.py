class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        if num < 0:
            num += 2**32
        hex_chars = "0123456789abcdef"
        ans = ""
        while num > 0:
            ans = hex_chars[num % 16] + ans
            num //= 16
        return ans
