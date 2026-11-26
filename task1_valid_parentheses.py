# Звіряє кожну закривальну дужку з останньою незакритою дужкою.
def isValid(s) -> bool:
    closing = {"(": ")", "[": "]", "{": "}"}
    expected = []
    for char in s:
        if char in closing:
            expected.append(closing[char])
        elif not expected or expected.pop() != char:
            return False
    return not expected


if __name__ == "__main__":
    assert isValid("()") is True
    assert isValid("()[]{}") is True
    assert isValid("(]") is False
    assert isValid("([)]") is False
    assert isValid("((") is False
    assert isValid("") is True
    assert isValid("]") is False
    assert isValid("{[()]}") is True
    assert isValid("[]}") is False
    print("OK")
