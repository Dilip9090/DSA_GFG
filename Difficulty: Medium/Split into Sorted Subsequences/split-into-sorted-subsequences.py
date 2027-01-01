class Solution:
    def minDecreasingSub(self, arr):
        # code here
        tails = []

        for num in arr:
            left = 0
            right = len(tails)

            while left < right:
                mid = (left + right) // 2

                if tails[mid] > num:
                    right = mid
                else:
                    left = mid + 1

            if left == len(tails):
                tails.append(num)
            else:
                tails[left] = num

        return len(tails)        