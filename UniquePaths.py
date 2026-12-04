class Solution(object):
    def uniquePaths(self, m, n):
        # matrix = []
        # for i in range(n):
        #     matrix.append([])
        #     for j in range(m):
        #         if i == 0 and j == 0:
        #             matrix[i].append('S')
        #         elif i == n-1 and j == m-1:
        #             matrix[i].append('E')
        #         else:
        #             matrix[i].append(0)

        # print(matrix)
        paths = [0]
        def dfs_helper(r, c):
            if r >= n or c >= m:
                return 
            if r == n-1 and c==m-1:
                paths[0]+=1
                return
            dfs_helper(r+1, c)
            dfs_helper(r, c+1)

        dfs_helper(0, 0)
        return paths[0]


sol = Solution()
print(sol.uniquePaths( m = 5, n = 4 ))