class Solution:
    def isValid(self, s: str) -> bool:
        stack: list[str] = []

        opening_brackets: dict[str, str] = {
            '{': '}',
            '(': ')',
            '[': ']',
        }

        closing_brackets: dict[str, str] = {
            '}': '{',
            ']': '[',
            ')': '('
        }

        for c in s:
            if c in opening_brackets:
                stack.append(c)
                continue

            if len(stack) == 0:
                return False 

            prev = stack.pop()

            if prev != closing_brackets[c]:
                return False 

        return True if len(stack) == 0 else False