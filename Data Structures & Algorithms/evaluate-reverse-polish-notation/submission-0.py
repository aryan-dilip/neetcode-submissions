class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        computes = []

        for token in tokens:
            if token == "+":
                n2 = computes.pop()
                n1 = computes.pop()
                computes.append(n1 + n2)
            elif token == "-":
                n2 = computes.pop()
                n1 = computes.pop()
                computes.append(n1 - n2)
            elif token == "*":
                n2 = computes.pop()
                n1 = computes.pop()
                computes.append(n1 * n2)
            elif token == "/":
                n2 = computes.pop()
                n1 = computes.pop()
                computes.append(int(n1 / n2))
            else:
                computes.append(int(token))

        return computes.pop()
