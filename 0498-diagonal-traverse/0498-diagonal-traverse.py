class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        # 00 01 10 20 11 02 12 21 22
        # 1  2  4  7  5  3  6  8  9

        result = []
        len_y = len(mat)
        len_x = len(mat[0])

        dw = True

        for total in range(len_y + len_x - 1):
            if dw:
                y = min(len_y - 1, total)
                x = total - y

                while x < len_x and y > -1:
                    result.append(mat[y][x])
                    y -= 1
                    x += 1
            else:
                x = min(len_x - 1, total)
                y = total - x

                while x > -1 and y < len_y:
                    result.append(mat[y][x])
                    y += 1
                    x -= 1
            dw = not dw
        
        return result
             

        