class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            n=len(s)
            temp = []
            for i in range(0, n, k):
                val = 0
                for j in range(i, min(i + k, n)):
                    val = val+int(s[j])
                temp.append(str(val))
            s = "".join(temp)
        return s
