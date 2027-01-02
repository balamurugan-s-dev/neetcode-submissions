class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for t in tokens:
            if t in ['+', '-', '*', '/']:
                num1 = st.pop()
                num2 = st.pop()
                st.append(self.calculate(int(num2), int(num1), t))

            else:
                st.append(t)
        return int(st.pop())

    def calculate(self, a, b, op):
        if op == '+':
            return a+b
        elif op == '-':
            return a-b
        elif op == '*':
            return a*b
        else:
            return a/b