class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n = len(digits)
        
        # (end of the array)
        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            
            # 9 turns to 0
            digits[i] = 0
        
        # If all digits 9 then 1 add
        return [1] + digits
