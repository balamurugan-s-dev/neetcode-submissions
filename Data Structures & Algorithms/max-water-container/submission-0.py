class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights)-1
        contain_water = 0
        while left < right:
            w = right - left
            h = min(heights[left], heights[right])
            contain_water = max(contain_water, w*h)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return contain_water