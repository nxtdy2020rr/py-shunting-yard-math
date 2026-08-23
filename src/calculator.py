def evaluate_postfix(tokens):
    stack = []
    for t in tokens:
        if t.isdigit():
            stack.append(int(t))
        else:
            b = stack.pop()
            a = stack.pop()
            if t == "+": stack.append(a + b)
            elif t == "*": stack.append(a * b)
    return stack[0]

def main():
    # Evaluates postfix for expression "2 3 + 4 *" which is (2 + 3) * 4
    expr = ["2", "3", "+", "4", "*"]
    print("Postfix expression:", " ".join(expr))
    print("Result:", evaluate_postfix(expr))

if __name__ == "__main__":
    main()
