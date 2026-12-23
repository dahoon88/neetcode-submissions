class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        new_list = []
        stack = []
        for p, s in zip(position, speed):
            time = (target - p) / s
            new_list.append((p,time))
        for t in sorted(new_list)[::-1]:
            if stack and stack[-1][1] >= t[1]:
                continue
            else:
                stack.append(t)
        
        return len(stack)