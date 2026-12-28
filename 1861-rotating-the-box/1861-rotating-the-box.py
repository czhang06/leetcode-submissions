class Solution:
    def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
        len_x = len(boxGrid[0])
        len_y = len(boxGrid)

        result = [['.'] * len_y for i in range(len_x)]

        for y in range(len_y):
            for x in range(len_x):
                result[x][len_y - y - 1] = boxGrid[y][x]
        

        len_y, len_x = len_x, len_y
        for y in range(len_y - 1, -1, -1):
            for x in range(len_x):
                if result[y][x] == "#":
                    ny = y
                    while ny + 1 < len_y and result[ny + 1][x] == '.':
                        ny += 1
                    result[ny][x], result[y][x] = result[y][x], result[ny][x]

        return result                    
                        
