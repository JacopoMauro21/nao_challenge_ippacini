# Choregraphe simplified export in Python.
from naoqi import ALProxy
import sys


def main(robotIP, port):
    names = list()
    times = list()
    keys = list()



    names.append("RShoulderPitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([2,2,2,1.5,1,0.5,0,-0.5,-1,-2])
    names.append("RShoulderRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([-3,-2,-2,-1,0,0,0,0,0,-1])
    names.append("RElbowRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([-1,-1,0,0,1,1,1,1,0,-1])
    names.append("RElbowYaw")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0, 0, 0,0,-0.5,-0.5,-0.5,-0.5,-0.5,-0.5])
    names.append("RHand")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([1,1,1,0,0,-1,-1,-1,0,1])
    names.append("RWristYaw")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([4, 4,4, 3,3,2,2,2,2,2])


    names.append("LShoulderPitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([2,2,2,1.5,1,0.5,0,-0.5,-1,-2])
    names.append("LShoulderRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([3,2,2,1,0,0,0,0,0,1])
    names.append("LElbowRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([1,1,0,0,-1,-1,-1,-1,0,1])
    names.append("LElbowYaw")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0, 0, 0,0,0.5,0.5,0.5,0.5,0.5,0.5])
    names.append("LHand")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([1,1,1,0,0,-1,-1,-1,0,1])
    names.append("LWristYaw")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([-4, -4,-4, -3,-3,-2,-2,-2,-2,- 2])

    # names.append("RAnklePitch")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([0,0,0,0,-0.01,-0.02,-0.03,-0.04,-0.05,-0.06])
    # names.append("LAnklePitch")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([0,0,0,0,-0.01,-0.02,-0.03,-0.04,-0.05,-0.06])

    names.append("RKneePitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,0,0,0,0,0.05,0.1,0.15,0.2,0.25])
    names.append("LKneePitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,0,0,0,0,0.05,0.1,0.15,0.2,0.25])
    names.append("RHipPitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,0,0,0,-0.05,-0.07,-0.1,-0.1,-0.1,-0.1])
    names.append("LHipPitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,0,0,0,-0.05,-0.07,-0.1,-0.1,-0.1,-0.1])

    try:
        ttsProxy = ALProxy("ALTextToSpeech", robotIP, port)
        motion = ALProxy("ALMotion", robotIP, port)
        motion.angleInterpolation(names, keys, times, True)

    except BaseException, err:
        print
        err

    try:
        postureProxy = ALProxy("ALRobotPosture", robotIP, port)
        postureProxy.goToPosture("Stand", 0.5)
    except  Exception, e:
        print
        "Could not create proxy to ALRobotPosture"


if __name__ == "__main__":
    robotIP = "127.0.0.1"
    port = 9559

    if len(sys.argv) <= 1:
        print
        "(robotIP default: 127.0.0.1)"
    elif len(sys.argv) <= 2:
        robotIP = sys.argv[1]
    else:
        port = int(sys.argv[2])
        robotIP = sys.argv[1]

    main(robotIP, port)
