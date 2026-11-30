class Solution:
    def searchMatrix(self, mat, x): 
    	# code here 
        n = len(mat)
        m = len(mat[0])
        ans = False
        
        for i in range(n):
            if mat[i][0] <= x and x <= mat[i][m-1]:
                ans = self.findthe(mat[i], x)
        return ans
    
    def findthe(self,arr, target):
        n = len(arr)
        low = 0
        high = n - 1
        
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] == target:
                return True
            elif arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return False        
    
    
    
    
    
    
    
    # 	n = len(mat)
    # 	m = len(mat[0])
    	
    	
    # 	for i in range(n):
    # 	    for j in range(m):
    # 	        if mat[i][j] == x:
    # 	            return True
    # 	return False            