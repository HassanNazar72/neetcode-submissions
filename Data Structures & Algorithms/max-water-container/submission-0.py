class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l =0
        r = len(heights)-1
        highest = 0
        while l<r:
            formula = (r-l)* min(heights[r], heights[l])
            highest = max(highest, formula)
            if heights[l]<heights[r]:
                l+=1
            elif heights[r]<heights[l]:
               r-=1
            else:
                l+=1
                r-=1
        return highest