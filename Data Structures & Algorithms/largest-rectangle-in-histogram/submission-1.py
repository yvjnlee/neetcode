class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        area=0

        for idx, height in enumerate(heights):
            stack=[]
            pointer=idx
            while pointer < len(heights):
                stack.append(heights[pointer])
                pointer+=1
                curr_area = min(stack) * len(stack)
                if curr_area > area:
                    area=curr_area
        return area