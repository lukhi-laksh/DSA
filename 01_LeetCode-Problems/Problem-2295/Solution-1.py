"""
Replace Elements in an Array

"""
class Solution(object):
    def arrayChange(self, nums, operations):
        m={}
        for i in range(len(nums)):
            m[nums[i]]=i
        for j in range(len(operations)):
            s=operations[j][0]
            p=operations[j][1]
            x=m[s]
            nums[x]=p
            del m[s]
            m[p]=x
        return nums

"""
Time Complexity: O(n + M)
Space Complexity: O(1)

"""