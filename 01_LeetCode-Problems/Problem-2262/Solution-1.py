"""
Total Apeal of a String

"""
class Solution(object):
    def appealSum(self, s):
        n=len(s)
        last=[-1]*26
        c=0
        for i,x in enumerate(s):
            j=ord(x)-ord('a')
            c+=(i-last[j])*(n-i)
            last[j]=i
        return c

"""
Time Complexity: O(n)
Space Complexity: O(1)

"""