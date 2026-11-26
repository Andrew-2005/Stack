# Зберігає індекси незакритих дужок і межу останнього розриву.
def longestValidParentheses(s) -> int:
    stack = [-1]
    longest = 0
    for index, char in enumerate(s):
        if char == "(":
            stack.append(index)
        else:
            stack.pop()
            if stack:
                longest = max(longest, index - stack[-1])
            else:
                stack.append(index)
    return longest


if __name__ == "__main__":
    assert longestValidParentheses("(()") == 2
    assert longestValidParentheses(")()())") == 4
    assert longestValidParentheses("") == 0
    assert longestValidParentheses("()(()") == 2
    assert longestValidParentheses("()(())") == 6
    assert longestValidParentheses("(((") == 0
    assert longestValidParentheses(")))") == 0
    assert longestValidParentheses("()())(())()") == 6
    assert longestValidParentheses("(" * 5000 + ")" * 5000) == 10_000
    print("OK")
