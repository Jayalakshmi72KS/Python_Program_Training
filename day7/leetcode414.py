class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        # Use a set to get distinct numbers and sort them in descending order
        distinct_nums = sorted(list(set(nums)), reverse=True)
        
        # If there are at least 3 distinct numbers, return the third one
        if len(distinct_nums) >= 3:
            return distinct_nums[2]
            
        # Otherwise, return the maximum (the first one in the sorted list)
        return distinct_nums[0]
