"""
First Bad Version

"""
def isBadVersion(mid):
        return 4 <= mid

class Solution(object):

    def firstBadVersion(self, n):
        r = n-1
        l = 0
        while(l<=r):
            mid = l + (r-l)/2
            if isBadVersion(mid)==False:
                l = mid+1
            else:
                r = mid-1
        return l

"""
Time Complexity: O(n log n)
Space Complexity: O(1)

"""