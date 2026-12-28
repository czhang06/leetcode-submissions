class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
        out = []

        while top <= bottom and left <= right:
            for x in range(left, right + 1):
                out.append(matrix[top][x])
            top += 1
            for y in range(top, bottom + 1):
                out.append(matrix[y][right])
            right -= 1
            if top <= bottom: 
                for x in range(right, left - 1, -1):
                    out.append(matrix[bottom][x])
                bottom -= 1
            if left <= right:
                for y in range(bottom, top - 1, -1):
                    out.append(matrix[y][left])
                left += 1
        return out

        