from count_house_segments_after_destruction import countHouseSegmentsAfterDestruction

def test1():
    assert countHouseSegmentsAfterDestruction([1, 2, 3, 6, 7, 9], [6, 3, 7, 2, 9, 1]) == [3, 3, 2, 2, 1, 0]

def test2():
    assert countHouseSegmentsAfterDestruction([1, 2, 3], [1]) == [1]

def test3():
    assert countHouseSegmentsAfterDestruction([1, 2, 3, 4], [1, 4, 2, 3]) == [1,1,1,0]

def test4():
    assert countHouseSegmentsAfterDestruction([10,11,12,20], [11, 20]) == [3, 2]