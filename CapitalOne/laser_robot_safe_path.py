# https://www.fastprep.io/problems/capitalone-laser-robot-safe-path
from typing import List

def laserRobotSafePath(numRows: int, numCols: int, curRow: int, curCol: int, laserCoordinates: List[List[int]]) -> int:
    # 1-indexed
    curRow -= 1
    curCol -= 1

    # build canMove matrix
    canMove = [[True] * numCols for _ in range(numRows)]

    for x, y in laserCoordinates:
        for r in range(numRows):
            canMove[r][y - 1] = False
        for c in range(numCols):
            canMove[x - 1][c] = False

    def dfs(x, y, dx, dy):
        nx, ny = x + dx, y + dy

        if nx < 0 or nx >= numRows or ny < 0 or ny >= numCols or not canMove[nx][ny]:
            return 0

        return 1 + dfs(nx, ny, dx, dy)

    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    res = 0
    for dx, dy in directions:
        res = max(res, dfs(curRow, curCol, dx, dy))

    return res

    