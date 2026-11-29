class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False
        charmap = {}
        wordmap = {}
        for c,w in zip(pattern, words):
            if charmap.get(c, w) != w or wordmap.get(w,c) != c:
                return False
            charmap[c] = w
            wordmap[w] = c
        return True