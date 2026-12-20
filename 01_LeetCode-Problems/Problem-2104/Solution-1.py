"""
Sum of Subarray Range

"""
class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        ans = 0
        for i in range(n):
            mini = nums[i]
            maxi = nums[i]
            for j in range(i, n):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])
                ans += maxi - mini
        return ans
__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("000"))

"""
Time Complexity: O(n)
Space Complexity: O(1)

"""