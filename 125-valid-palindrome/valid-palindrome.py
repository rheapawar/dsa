class Solution:
    def isPalindrome(self, s: str) -> bool:
        slower = s.lower()
        l = 0
        r = len(s) - 1
        while l < r:
            if not slower[l].isalnum():
                l+=1
                continue
            if not slower[r].isalnum():
                r -= 1
                continue
            if slower[l] != slower[r]:
                return False
            l += 1
            r -= 1
        return True