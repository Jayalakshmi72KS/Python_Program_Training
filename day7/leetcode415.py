class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        res = []
        carry = 0
        p1 = len(num1) - 1
        p2 = len(num2) - 1
        
        # Iterate from the end of both strings
        while p1 >= 0 or p2 >= 0 or carry:
            # Convert character to int using its ASCII value
            digit1 = ord(num1[p1]) - ord('0') if p1 >= 0 else 0
            digit2 = ord(num2[p2]) - ord('0') if p2 >= 0 else 0
            
            # Calculate sum and carry
            total = digit1 + digit2 + carry
            carry = total // 10
            res.append(str(total % 10))
            
            p1 -= 1
            p2 -= 1
            
        # Reverse the result list and join into a string
        return "".join(res[::-1])
