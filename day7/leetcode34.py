class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        def binarySearch(find_left: bool) -> int:
            left, right = 0, len(nums) - 1
            bound_index = -1
            
            while left <= right:
                mid = left + (right - left) // 2
                
                if nums[mid] == target:
                    bound_index = mid
                    if find_left:
                        right = mid - 1  
                    else:
                        left = mid + 1   
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
                    
            return bound_index

        start = binarySearch(find_left=True)
        end = binarySearch(find_left=False)
        
        return [start, end]


