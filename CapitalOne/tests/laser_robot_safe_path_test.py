from laser_robot_safe_path import laserRobotSafePath

def test1():
    assert laserRobotSafePath(8, 8, 5, 3, [[1, 6], [2, 8]]) == 3

def test2():
    assert laserRobotSafePath(12, 12, 6, 6, [[1,1],[4,10],[9,3]]) == 3

def test3():
    assert laserRobotSafePath(20, 20, 10, 10, [[1,1],[5,15],[15,5],[20,20]]) == 4

def test4():
    assert laserRobotSafePath(20, 8, 19, 2, [[10,7],[18,8]]) == 4