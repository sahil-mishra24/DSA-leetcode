import math

class Solution:
    def getPermutation(self, n, k):
        nums = list(range(1, n+1))
        k -= 1
        ans = ""

        for i in range(n-1, -1, -1):
            fact = math.factorial(i)
            index = k // fact

            ans += str(nums[index])
            nums.pop(index)

            k %= fact

        return ans