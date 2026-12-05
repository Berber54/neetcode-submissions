class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        c1 = [0] * 26
        c2 = [0] * 26
        l = 0
        r = len(s1)

        for i in range(len(s1)):
            c1[ord(s1[i]) - ord('a')] += 1
            c2[ord(s2[i]) - ord('a')] += 1

        while r < len(s2):
            if c1 == c2:
                return True
            c2[ord(s2[l]) - ord('a')] -= 1
            c2[ord(s2[r]) - ord('a')] += 1
            l += 1
            r += 1

        return c1 == c2