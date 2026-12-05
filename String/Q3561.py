class Solution:
    def resultingString(self, s: str) -> str:
        l = []
        for i in s:
            if l and abs(ord(l[-1]) - ord(i)) in (1, 25):
                l.pop()
            else:
                l.append(i)
        return "".join(l)
