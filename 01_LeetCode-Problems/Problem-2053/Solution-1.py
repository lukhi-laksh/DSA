"""
Kth Distinct String in an Array

"""
class Solution(object):
    def kthDistinct(self, arr, k):
        distinct=0
        count={}
        for word in arr:
            if word in count:
                count[word]+=1
            else:
                count[word]=1
        for word in arr:
            if count[word]==1:
                distinct+=1
                if distinct==k: return word
            
        return ""

"""
Time Complexity: O(n)
Space Complexity: O(n)

"""