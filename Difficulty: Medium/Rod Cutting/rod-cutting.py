class Solution:
    def cutRod(self, price: list[int]) -> int:
        # code here
        n = len(price)
        dp = [0] * (n+1)

        for i in range(n):
            for j in range(i+1, n+1):
                dp[j] = max(dp[j], price[i] + dp[j-i-1])

        return dp[n]
    
    # def find(self, idx, N, price,dp):
    #     if idx == 0:
    #         return N*(price[0])
    #     if dp[idx][N] != -1:
    #         return dp[idx][N]
    #     nottake = 0 + self.find(idx-1, N, price, dp)  
    #     take = float('-inf')
    #     roadlen = idx + 1
    #     if roadlen <= N:
    #         take = price[idx] + self.find(idx, N - roadlen, price, dp)
    #     dp[idx][N] = max(take, nottake)    
    #     return dp[idx][N]









# class Solution:
#     def cutRod(self, price: list[int]) -> int:
#         # code here
#         n = len(price)
#         dp = [[-1]*(n+1) for _ in range(n)]
#         return self.find(n-1, n, price,dp)
    
#     def find(self, idx, N, price,dp):
#         if idx == 0:
#             return N*(price[0])
#         if dp[idx][N] != -1:
#             return dp[idx][N]
#         nottake = 0 + self.find(idx-1, N, price, dp)  
#         take = float('-inf')
#         roadlen = idx + 1
#         if roadlen <= N:
#             take = price[idx] + self.find(idx, N - roadlen, price, dp)
#         dp[idx][N] = max(take, nottake)    
#         return dp[idx][N]