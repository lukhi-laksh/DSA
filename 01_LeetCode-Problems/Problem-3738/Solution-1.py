class Solution(object):
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        ans = 2
        no_rep = 1
        prev_no_rep = 0
        rep_past = 1     
        for i in xrange(1, n):
            cur = nums[i]
            prev = nums[i - 1]
            rep_here = no_rep + 1
            next_rep_past = rep_past + 1 if cur >= prev else 1
            if i >= 2 and cur >= nums[i - 2]:
                bridge = prev_no_rep + 2
                if bridge > next_rep_past:
                    next_rep_past = bridge
            next_no_rep = no_rep + 1 if cur >= prev else 1
            if i >= next_no_rep and next_no_rep + 1 > next_rep_past:
                next_rep_past = next_no_rep + 1

            if rep_here > ans:
                ans = rep_here
            if next_rep_past > ans:
                ans = next_rep_past

            prev_no_rep = no_rep
            no_rep = next_no_rep
            rep_past = next_rep_past

        return ans