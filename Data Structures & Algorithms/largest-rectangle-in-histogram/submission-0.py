class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0

        for i, h in enumerate(heights + [0]):
            start = i
            while stack and stack[-1][1] > h:
                pos, height = stack.pop()
                width = i - pos
                best = max(best, width * height)
                start = pos
            
            stack.append((start, h))

        return best
