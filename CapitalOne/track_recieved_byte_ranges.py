# https://www.fastprep.io/problems/capital-one-track-received-byte-ranges
from typing import List
import bisect

def trackRecievedByteRanges(chunks: List[List[int]]) -> List[List[str]]:
    intervals = []
    lefts = []
    res = []

    for l, r in chunks:
        i = bisect.bisect_left(lefts, l)

        # check if current chunk overlaps with previous interval
        if i > 0 and intervals[i - 1][1] >= l - 1:
            i -= 1
            l = min(l, intervals[i][0])

        # check if chunk overlaps with next interval
        j = i
        while j < len(intervals) and intervals[j][0] <= r + 1:
            r = max(r, intervals[j][1])
            j += 1

        intervals[i:j] = [[l, r]]
        lefts[i:j] = [l]

        res.append([f"{a}:{b}" for a, b in intervals])

    return res
