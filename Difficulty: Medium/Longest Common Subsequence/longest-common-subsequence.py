class Solution:
    def lcs(self, s1: str, s2: str) -> int:
        # code here
        n = len(s1)
        m = len(s2)
        prev = [0]*(m+1)
        curr = [0]*(m+1)
        
        
        for j in range(m+1):
            prev[j] = 0
        
        
        for i in range(1, n+1):
            for j in range(1, m+1):
                if s1[i-1] == s2[j-1]:
                    curr[j] = (1+ prev[j-1])
                else:
                    curr[j] = max((prev[j]), (curr[j-1]))
            prev = curr[:]      
        return prev[m]
    
    
    
    
    
    
    
    
    
    
    #     n = len(s1)
    #     m = len(s2)
    #     arr = [[-1]*(m+1) for i in range(n+1)]
        
    #     return self.LCS(n, m, s1, s2, arr)
    
    # def LCS(self, i, j, s1, s2, arr):
    #     if i == 0 or j == 0:
    #         return 0
    #     if arr[i][j] != -1:
    #         return arr[i][j]
    #     if s1[i-1] == s2[j-1]:
    #         return (1+ self.LCS(i-1,j-1,s1,s2, arr))
    #     arr[i][j] = max(self.LCS(i-1,j,s1,s2, arr), self.LCS(i, j-1, s1, s2, arr))    
    #     return arr[i][j]