class Solution:
    def hasTripletSum(self, arr, target):
        # Code Here
        arr.sort()
        n = len(arr)
        
        
        for i in range(n):
            # while j < k:
            j = i +1
            k = n-1
            while j < k:    
                sum1 = arr[i] + arr[j] + arr[k]
            
            # while j < k:
                if sum1 == target:
                    return True
                elif sum1 < target:
                    if j+1 < n:
                        j += 1
                elif sum1 > target:
                    if k - 1 > 0:
                        k -= 1
        return False                