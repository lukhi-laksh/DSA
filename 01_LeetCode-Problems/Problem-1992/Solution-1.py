"""
Find All Groups of Farmland

"""
class Solution(object):
    def findFarmland(self, land):
        n=len(land)
        m=len(land[0])
        result=[]
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                   t = i == 0 or land[i - 1][j] == 0
                   l= j == 0 or land[i][j - 1] == 0
                   if t and l:
                            r2, c2 = i, j
                            while r2 + 1 < n and land[r2 + 1][j] == 1:
                                     r2 += 1
                            while c2 + 1 < m and land[i][c2 + 1] == 1:
                                     c2 += 1
                            result.append([i, j, r2, c2])

        return result

"""
Time Complexity: O(n * m)
Space Complexity: O(1)


"""