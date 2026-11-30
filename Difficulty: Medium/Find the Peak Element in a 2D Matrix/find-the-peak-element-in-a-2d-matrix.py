class Solution:
    def findPeakGrid(self, mat):
        # code here
        n = len(mat)
        m = len(mat[0])
        low = 0
        high = n - 1
        
        while low <= high:
            mid = (low + high) // 2
            maxi = self.maxele(mat[mid])
            up = mat[mid-1][maxi] if mid > 0 else float('-inf')
            down = mat[mid+1][maxi] if mid < n - 1 else float('-inf')
            
            curr = mat[mid][maxi]
            
            if curr >= up and curr >= down:
                return [mid,maxi]
            elif curr < up:
                high = mid - 1
            else:
                low = mid + 1
                
        return [-1,-1]        
    
    def maxele(self, arr):
        n = len(arr)
        ans = 0
        for i in range(n):
            if arr[i] > arr[ans]:
                ans = i
                
        return ans        
        
        
        
        
        
        
        
        
        
        
        
        # n = len(mat)
        # m = len(mat[0])
        
        # for i in range(n):
        #     for j in range(m):
                
        #         top = mat[i-1][j] if i > 0 else float('-inf')
        #         bott = mat[i+1][j] if i < n - 1 else float('-inf')
        #         left = mat[i][j-1] if j > 0 else float('-inf')
        #         right = mat[i][j+1] if j < m - 1 else float('-inf')
                
        #         curr = mat[i][j]
                
        #         if curr >= top and curr >= bott and curr >= left and curr >= right:
        #             return [i,j]
        # return False        