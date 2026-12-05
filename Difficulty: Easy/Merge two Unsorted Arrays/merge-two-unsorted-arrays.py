class Solution:
    def sortedMerge(self, a, b):
        # code here
        a.sort()
        b.sort()
        
        arr = []
        
        n = len(a)
        m = len(b)
        low = 0 
        high = 0
        
        while low < n and high < m:
            if a[low] < b[high]:
                arr.append(a[low])
                low +=1
            else:
                arr.append(b[high])
                high += 1
        while low < n:
            arr.append(a[low])
            low += 1
        while high < m:
            arr.append(b[high])
            high += 1
        return arr    