# Зберігає разом із кожним значенням мінімум на момент його додавання.
class MinStack:
    # Створює порожній стек пар.
    def __init__(self):
        self._items = []

    # Додає значення й оновлений мінімум.
    def push(self, val) -> None:
        minimum = min(val, self.getMin()) if self._items else val
        self._items.append((val, minimum))

    # Видаляє верхнє значення разом із відповідним мінімумом.
    def pop(self) -> None:
        self._items.pop()

    # Читає значення з вершини стека.
    def top(self) -> int:
        return self._items[-1][0]

    # Читає мінімум із верхньої пари.
    def getMin(self) -> int:
        return self._items[-1][1]


if __name__ == "__main__":
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.getMin() == -3
    assert stack.pop() is None
    assert stack.top() == 0
    assert stack.getMin() == -2

    stack = MinStack()
    stack.push(5)
    assert stack.top() == stack.getMin() == 5
    stack.push(2)
    stack.push(2)
    stack.pop()
    assert stack.top() == stack.getMin() == 2
    stack.pop()
    assert stack.getMin() == 5
    stack.pop()
    stack.push(9)
    assert stack.top() == stack.getMin() == 9
    print("OK")
