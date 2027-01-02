class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for t in tokens:
            if t in ['+', '-', '*', '/']:
                num1 = st.pop()
                num2 = st.pop()
                st.append(self.calculate(num2, num1, t))

            else:
                st.append(int(t))
        return st.pop()

    def calculate(self, a, b, op):
        if op == '+':
            return a+b
        elif op == '-':
            return a-b
        elif op == '*':
            return a*b
        else:
            return abs(a) // abs(b) * (1 if a * b >= 0 else -1)