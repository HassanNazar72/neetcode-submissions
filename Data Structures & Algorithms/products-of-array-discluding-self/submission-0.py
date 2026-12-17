class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        output = [1] * n
        # Pass 1: Left to right
        left = 1
        for i in range(n):
            output[i] = left       # Step 1: store what's to the left
            left *= nums[i]        # Step 2: include nums[i] for the next slot
        # Pass 2: Right to left
        right = 1
        for i in range(n - 1, -1, -1):
            output[i] *= right     # Step 1: multiply by what's to the right
            right *= nums[i]       # Step 2: include nums[i] for the previous slot
        return output