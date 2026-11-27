class Solution:
    def checkString(self, s: str) -> bool:
        flag_b=0
        flag_a=0
        n=len(s)
        for i in range(n):
            if s[i]=='b':
                flag_b=1
            if s[i]=='a' and flag_b==1:
                return False
        return True
