class MinStack:

    def __init__(self):
        self.stack = []
        self.prefix_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        curr_min = min(val, self.prefix_stack[-1]) if self.prefix_stack else val
        self.prefix_stack.append(curr_min)


    def pop(self) -> None:
        self.stack.pop()
        self.prefix_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        # if we need to operate this func with O(1), we need extra O(n) space to store the min. 
        # it's convienent to use heap to find min, but it takes O(nlogn) to store it. 
        # so we need to use stack or hash
        # prefix stack.
        return self.prefix_stack[-1]

