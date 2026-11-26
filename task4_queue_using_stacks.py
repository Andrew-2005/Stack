# Приймає нові елементи одним стеком, а видає їх іншим.
class MyQueue:
    # Створює два порожні стеки.
    def __init__(self):
        self._incoming = []
        self._outgoing = []

    # Переносить елементи у зворотному порядку, коли стек видачі порожній.
    def _prepare_front(self) -> None:
        if not self._outgoing:
            while self._incoming:
                self._outgoing.append(self._incoming.pop())

    # Додає елемент у стек приймання.
    def push(self, x) -> None:
        self._incoming.append(x)

    # Виймає найстаріший елемент черги.
    def pop(self) -> int:
        self._prepare_front()
        return self._outgoing.pop()

    # Читає перший елемент, повертаючи його на вершину стека.
    def peek(self) -> int:
        value = self.pop()
        self._outgoing.append(value)
        return value

    # Перевіряє, чи обидва стеки порожні.
    def empty(self) -> bool:
        return not self._incoming and not self._outgoing


if __name__ == "__main__":
    queue = MyQueue()
    assert queue.empty() is True
    queue.push(1)
    queue.push(2)
    assert queue.peek() == 1
    assert queue.pop() == 1
    assert queue.empty() is False

    queue.push(3)
    assert queue.peek() == 2
    assert queue.peek() == 2
    assert queue.pop() == 2
    assert queue.pop() == 3
    assert queue.empty() is True
    queue.push(0)
    assert queue.peek() == 0 and queue.pop() == 0
    assert queue.empty() is True
    print("OK")
