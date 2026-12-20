class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
    
        sorted_nums = sorted(nums)
        counter = 1
        longest = 1
    
        for i in range(len(sorted_nums) - 1):
            if sorted_nums[i + 1] == sorted_nums[i]:
                continue  # Skip duplicates without resetting or incrementing
            elif sorted_nums[i + 1] - 1 == sorted_nums[i]:
                counter += 1
                longest = max(longest, counter)
            else:
                counter = 1
    
        return longest