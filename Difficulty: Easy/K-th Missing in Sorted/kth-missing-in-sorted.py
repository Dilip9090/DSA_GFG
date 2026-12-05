class Solution:
    def KthMissingElement(self, arr, k): 
        # Code Here
        n = len(arr)

        total = arr[-1] - arr[0] + 1 - n

        if k > total:
            return -1

        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            missing = arr[mid] - arr[0] - mid

            if missing < k:
                low = mid + 1
            else:
                high = mid - 1

        return arr[0] + low + k - 1