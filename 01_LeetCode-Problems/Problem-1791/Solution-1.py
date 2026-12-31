"""
Find Center of Star Graph

"""
class Solution(object):
    def findCenter(self, edges):
        a,b=0,0
        p,q=edges[0][0],edges[0][1]
        for x in edges:
            if x[0]==p: a+=1
            if x[1]==q: b+=1
        return p if a>b else q

"""
Time Complexity: O(n)
Space Complexity: O(1)

"""