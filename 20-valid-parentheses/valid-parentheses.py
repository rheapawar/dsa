class Solution:
    def isValid(self, s: str) -> bool:
        brackets = []
        for b in s:
            if b == '(':
                brackets.append(')')
            elif b == '{':
                brackets.append('}')
            elif b == '[':
                brackets.append(']')
            elif len(brackets) != 0 and brackets[-1] == b:
                brackets.pop()
            else:
                return False
        return len(brackets) == 0