class Solution:
    def median(self, mat: list[list[int]]) -> int:
    	# code here
        n = len(mat)
        m = len(mat[0])
        req = (n*m)//2
        low = min(row[0] for row in mat)
        high = max(row[-1] for row in mat)
        
        while low <= high:
            mid = (low + high) // 2
            count = self.blackbox(mat, mid)
            if count <= req:
                low = mid + 1
            else:
                high = mid - 1
        return low
        
    
    def blackbox(self,arr, target):
        count = 0
        n = len(arr)
        m = len(arr[0])
        
        for i in range(n):
            count += self.count(arr[i], target)
        return count    
        
    
    def count(self,arr, target):
        n = len(arr)
        low = 0
        high = n-1
        
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] > target:
                high = mid - 1
            else:
                low = mid + 1
        return low      
    
    
    
    
    
    
    
    
    # 	arr = []
    	
    # 	n = len(mat)
    # 	m = len(mat[0])
    	
    # 	for i in range(n):
    # 	    for j in range(m):
    # 	        arr.append(mat[i][j])
    	
    # 	arr.sort()
    	
    # 	return (arr[(n*m)//2])