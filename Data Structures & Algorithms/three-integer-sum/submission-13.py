class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        sorted_nums = sorted(nums)
        
        for i, a in enumerate(sorted_nums):
            if i > 0 and a == sorted_nums[i - 1]:
                continue
            left = i + 1
            right = len(sorted_nums) - 1
            
            while left < right:
                calculated_sum = a + sorted_nums[left] + sorted_nums[right]
                if calculated_sum == 0:
                    result.append([a, sorted_nums[left], sorted_nums[right]])
                    left += 1
                    while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                        left += 1
                elif calculated_sum < 0:
                    left += 1
                else:
                    right -= 1
                    
        return result