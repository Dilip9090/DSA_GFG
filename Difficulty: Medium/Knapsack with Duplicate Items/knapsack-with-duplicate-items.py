class Solution:
    def knapSack(self, val, wt, capa):
        # code here
        n = len(val)
        dp = [[-1]*(capa+1) for _ in range(n)]
        
        return self.find(n-1, capa, val, wt,dp)
    
    
    def find(self, idx, capa, val, wt,dp):
        if idx == 0:
            return ((capa//wt[idx]) * val[idx])
        if dp[idx][capa] != -1:
            return dp[idx][capa]
        nottake = 0 + self.find(idx-1, capa, val, wt,dp)
        take = 0 
        if wt[idx] <= capa:
            take = val[idx] + self.find(idx, capa-wt[idx], val, wt,dp)
        dp[idx][capa] = max(take, nottake)    
        return dp[idx][capa]