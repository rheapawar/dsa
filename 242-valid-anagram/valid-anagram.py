class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = {}
        if len(s) != len(t):
            return False
        for c in s:
            counts[c] = counts.get(c,0) + 1
        for c in t:
            counts[c] = counts.get(c,0) - 1
        return all(v == 0 for v in counts.values())
                