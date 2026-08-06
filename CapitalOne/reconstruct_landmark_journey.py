# https://www.fastprep.io/problems/capital-one-reconstruct-landmark-journey
from typing import List
from collections import defaultdict

def reconstructLandmarkJourney(travelPhotos: List[List[int]]) -> List[int]:
    adj = defaultdict(list)

    for u, v in travelPhotos:
        adj[u].append(v)
        adj[v].append(u)

    unique = len(adj.keys())

    curr = None
    for key in adj:
        if len(adj[key]) == 1:
            curr = key
            break

    res = []
    visited = set([curr])

    while len(res) < unique:
        res.append(curr)

        if curr in adj:
            for neighbor in adj[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    curr = neighbor
                    break

    return res
        

        

