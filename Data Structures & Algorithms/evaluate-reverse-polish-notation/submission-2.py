from typing import List
import math

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack: list[int] = []

        def evalToken(op: str, a: int, b: int) -> int:
            match op:
                case "+": return a + b
                case "-": return a - b
                case "*": return a * b
                case "/": return math.trunc(a / b)  # truncate toward 0

        ops = {"+", "-", "*", "/"}

        for tok in tokens:
            if tok not in ops:
                stack.append(int(tok))
            else:
                b = stack.pop()
                a = stack.pop()
                stack.append(evalToken(tok, a, b))

        return stack[-1]
