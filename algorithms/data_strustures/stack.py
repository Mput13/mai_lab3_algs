class Stack:
    def __init__(self):
        self.stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        if self.is_empty():
            raise IndexError("Empty stack")
        return self.stack.pop()

    def peek(self) -> int:
        if self.is_empty():
            raise IndexError("Empty stack")
        return self.stack[-1]

    def is_empty(self) -> bool:
        return not self.stack

    def __len__(self) -> int:
        return len(self.stack)


class StackMin(Stack):
    def __init__(self):
        super().__init__()
        self.min_stack = []

    def push(self, x: int) -> None:
        super().push(x)
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)

    def pop(self) -> int:
        x = super().pop()
        if x == self.min_stack[-1]:
            self.min_stack.pop()
        return x

    def min(self) -> int:
        if not self.min_stack:
            raise IndexError("Empty stack")
        return self.min_stack[-1]
