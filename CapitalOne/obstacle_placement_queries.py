# https://www.fastprep.io/problems/capital-one-obstacle-placement-queries
from typing import List
import bisect

def obstaclePlacementQueries(operations: List[List[int]]) -> str:
    # sorted list --> faster find time
    obstacles = []
    res = ""

    for query in operations:
        op, x = query[0], query[1]

        if op == 1:
            bisect.insort(obstacles, x)
        else:
            size = query[2]
            start = x - size

            # find an obstacle in this block interval
            i = bisect.bisect_left(obstacles, start)

            if i < len(obstacles) and obstacles[i] < x:
                res += "0"
            else:
                res += "1"

    return res
            

