class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        L, R = 0, len(heights) -1
        while L < R:
            capacity = min(heights[L], heights[R]) * (R - L)
            res = max(res, capacity)
            if heights[L] < heights[R]:
                L += 1
            else:
                R -= 1

        return res

        