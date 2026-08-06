from reconstruct_landmark_journey import reconstructLandmarkJourney

def test1():
    assert reconstructLandmarkJourney([[3, 5], [1, 4], [2, 4], [1, 5]]) == [3, 5, 1, 4, 2]

def test2():
    assert reconstructLandmarkJourney([[40,50],[10,20],[30,40],[20,30]]) == [50,40,30,20,10]

def test3():
    assert reconstructLandmarkJourney([[2,3],[4,5],[3,4],[1,2]]) == [5,4,3,2,1]

def test4():
    assert reconstructLandmarkJourney([[-3,-2],[-1,0],[-2,-1]]) == [-3,-2,-1,0]