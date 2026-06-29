class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        if not matrix:#empty matrix 
            return res
        #4 bountries     
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        
        while left <= right and top <= bottom:#repeat(matrix cross avanaa vareee)
            # (Right)
            for i in range(left, right + 1):
                res.append(matrix[top][i])
            top += 1
            
            #  (Down )
            for i in range(top, bottom + 1):
                res.append(matrix[i][right])
            right -= 1
            
            # Check(row exist avunundooo)
            if not (left <= right and top <= bottom):
                break
            #left    
            for i in range(right, left - 1, -1):
                res.append(matrix[bottom][i])
            bottom -= 1
            
            # Check ( column exist avunudooo)
            for i in range(bottom, top - 1, -1):
                res.append(matrix[i][left])
            left += 1
            
        return res

       
        for i in range(bottom, top - 1, -1):
            res.append(matrix[i][left])
        left += 1
        return res

    
  