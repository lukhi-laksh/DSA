"""
Minimum Deletions for At Most K Distinct Characters

"""
class Solution(object):
    def minDeletion(self, s, k):
        d={}
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        a=[]
        for key,val in d.items():
            a.append([key,val])
        a.sort(key=lambda x:(x[1]))
        c=0
        for i in range(0,len(d)-k):
            c+=a[i][1]
        return c


"""
Time Complexity: O(n log n)
Space Complexity: O(n)

"""