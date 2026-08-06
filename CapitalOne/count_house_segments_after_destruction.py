# https://www.fastprep.io/problems/capitalone-count-house-segments-after-destruction
from typing import List

def countHouseSegmentsAfterDestruction(houses: List[int], queries: List[int]) -> List[int]:
    # get starting number of segments
    houses_set = set(houses)
    segments = 0

    # if h - 1 exists, its not the start of a segment
    for h in houses_set:
        if h - 1 not in houses_set:
            segments += 1

    res = []
    for q in queries:
        houses_set.discard(q)
        left = q - 1 in houses_set
        right = q + 1 in houses_set

        if not left and not right:
            segments -= 1
        elif left and right:
            segments += 1

        res.append(segments)

    return res

        

