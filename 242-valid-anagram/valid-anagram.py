class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = {}
        if len(s) != len(t):
            return False
        for c in s:
            if c in counts:
                counts[c]+=1
            else:
                counts[c] = 1
        for c in t:
            if c in counts:
                counts[c]-=1
        for val in counts.values():
            if val!=0:
                return False
        return True
                