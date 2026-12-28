class Solution:
    def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
        m, n = len(boxGrid), len(boxGrid[0])

        for row in boxGrid:
            empty = n - 1                     
            for x in range(n - 1, -1, -1):
                if row[x] == '*':             
                    empty = x - 1
                elif row[x] == '#':           
                    row[x], row[empty] = '.', '#'
                    empty -= 1

        return [[boxGrid[m - 1 - y][x] for y in range(m)] for x in range(n)]        
                        
