class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = []
        for col in zip(*strs):
            if(len(set(col)) == 1):
                prefix.append(col[0])
            else:
                break
        return "".join(prefix)
        