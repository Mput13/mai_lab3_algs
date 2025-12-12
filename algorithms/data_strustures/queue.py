from algorithms.data_strustures.stack import Stack


class Queue:
    def __init__(self):
        self.stack_in = Stack()
        self.stack_out = Stack()

    def enqueue(self, x: int) -> None:
        self.stack_in.push(x)

    def dequeue(self) -> int:
        if self.is_empty():
            raise IndexError("Empty queue")
        self._stack_in_to_stack_out()
        return self.stack_out.pop()

    def front(self) -> int:
        if self.is_empty():
            raise IndexError("Empty queue")
        self._stack_in_to_stack_out()
        return self.stack_out.peek()

    def _stack_in_to_stack_out(self) -> None:
        if self.stack_out.is_empty():
            while not self.stack_in.is_empty():
                self.stack_out.push(self.stack_in.pop())

    def is_empty(self) -> bool:
        return self.stack_in.is_empty() and self.stack_out.is_empty()

    def __len__(self) -> int:
        return len(self.stack_in) + len(self.stack_out)
