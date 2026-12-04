class Solution(object):
    def maximalRectangle(self, matrix):
        res = [] 
        if not len(matrix):
            return res

        def getrectlen(p1, p2, rows, columns):
            if matrix[p1][p2] == "0":
                return 0
            breath = 0
            length = 0
            i, j = p1, p2
            some = False
            if p1 == 2 and p2 == 3:
                some = True
            while i < rows and matrix[i][p2] == "1":
                breath +=1
                i=i+1
            while j < columns and matrix[p1][j] == "1":
                length +=1
                j=j+1
            i, j = p1, p2 
            if length > breath:
                for k in range(breath):
                    for l in range(length):
                        if matrix[p1+k][j+l] == "1":
                            continue 
                        else:
                            length = l
                            break
            else:
                for k in range(length):
                    for l in range(breath):
                        if matrix[i+l][p2+k] == "1":
                            continue 
                        else:
                            breath = l
                            break

            return length*breath

        rows, columns = len(matrix), len(matrix[0])
        r = -1
        for row in range(rows):
            temp = []
            for col in range(columns):
                a = getrectlen(row, col, rows, columns)
                if a > r:
                    r = a
                temp.append(a)                
            res.append(temp)
        print(res)
        return r





sol = Solution()
matrix = [
    ["1","1","1","1","1","1","1","1"],
    ["1","1","1","1","1","1","1","0"],
    ["1","1","1","1","1","1","1","0"],
    ["1","1","1","1","1","0","0","0"],
    ["0","1","1","1","1","0","0","0"]]
print(sol.maximalRectangle(matrix))