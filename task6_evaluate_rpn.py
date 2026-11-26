# Кладе числа у стек і застосовує оператор до двох останніх операндів.
def evalRPN(tokens) -> int:
    stack = []
    for token in tokens:
        if token not in {"+", "-", "*", "/"}:
            stack.append(int(token))
            continue

        right = stack.pop()
        left = stack.pop()
        if token == "+":
            result = left + right
        elif token == "-":
            result = left - right
        elif token == "*":
            result = left * right
        else:
            # Перетворення на int відкидає дробову частину в напрямку нуля.
            result = int(left / right)
        stack.append(result)
    return stack.pop()


if __name__ == "__main__":
    assert evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    assert evalRPN(["-7", "2", "/"]) == -3
    assert evalRPN(["-42"]) == -42
    assert evalRPN(["7", "-2", "/"]) == -3
    assert evalRPN(["-1", "2", "/"]) == 0
    assert evalRPN(["2", "5", "-"]) == -3
    print("OK")
