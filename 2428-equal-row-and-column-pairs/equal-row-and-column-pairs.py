class Solution(object):
    def equalPairs(self, grid):
        count=0
        for i in range(len(grid)):
            columns=[]
            for j in range(len(grid)):
                columns.append(grid[j][i])
            for row in grid:
                if columns==row:
                    count+=1
        return count