# Зберігає попередні частини й множник для кожного відкритого блока.
def decodeString(s) -> str:
    stack = []
    parts = []
    repeat = 0
    for char in s:
        if char.isdecimal():
            repeat = repeat * 10 + int(char)
        elif char == "[":
            stack.append((parts, repeat))
            parts = []
            repeat = 0
        elif char == "]":
            previous, multiplier = stack.pop()
            previous.append("".join(parts) * multiplier)
            parts = previous
        else:
            parts.append(char)
    return "".join(parts)


if __name__ == "__main__":
    assert decodeString("3[a]2[bc]") == "aaabcbc"
    assert decodeString("3[a2[c]]") == "accaccacc"
    assert decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert decodeString("10[a]") == "aaaaaaaaaa"
    assert decodeString("") == ""
    assert decodeString("abc") == "abc"
    assert decodeString("x2[a10[b]c]y") == "x" + ("a" + "b" * 10 + "c") * 2 + "y"
    assert decodeString("1[" * 1500 + "z" + "]" * 1500) == "z"
    print("OK")
