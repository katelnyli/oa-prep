from obstacle_placement_queries import obstaclePlacementQueries

def test1():
    assert obstaclePlacementQueries([[2, 0, 2], [1, 1], [2, 0, 2], [2, 2, 2]]) == "110"

def test2():
    assert obstaclePlacementQueries([[1,5],[2,8,3],[2,8,2],[2,5,3]]) == "011"

def test3():
    assert obstaclePlacementQueries([[2,3,3],[2,3,3],[1,0],[2,3,3]]) == "110"

def test4():
    assert obstaclePlacementQueries([[1,-2147483648],[2,-2147483647,2],[2,-2147483648,1]]) == "01"