class Solution:
    def rowWithMax1s(self, arr: list[list[int]]) -> int:
        # code here
        n = len(arr)
        m = len(arr[0])
        count_max = 0
        count_idx = -1
        
        for i in range(n):
            count_once = self.findthe(arr[i], 1)
            if count_once > count_max:
                count_max = count_once
                count_idx = i
        return count_idx        
    
    
    def findthe(self, arr, x):
        n = len(arr)
        low = 0
        high = n - 1
        ans = n
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] >= x:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return (n - ans)         
        
        
        
        
        
        
        
        
        
        
        
        
        
        # n = len(arr)
        # m = len(arr[0])
        # max_sum = -1
        # max_row = -1
        # for i in range(n):
        #     sum1 = 0
        #     for j in range(m):
        #         sum1 += arr[i][j]
        #     if sum1 > max_sum:
        #         max_sum = sum1
        #         max_row = i
        # return max_row     