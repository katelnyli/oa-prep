from track_recieved_byte_ranges import trackRecievedByteRanges

def test1():
    assert trackRecievedByteRanges([[1,1],[2,2],[3,3]]) == [["1:1"], ["1:2"], ["1:3"]]

def test2():
    assert trackRecievedByteRanges([[10,20],[12,14]]) == [["10:20"], ["10:20"]]

def test3():
    assert trackRecievedByteRanges([[100,110],[1,2],[50,60]]) == [["100:110"], ["1:2", "100:110"], ["1:2", "50:60", "100:110"]]

def test4():
    assert trackRecievedByteRanges([[10,20],[15,25]]) == [["10:20"], ["10:25"]]