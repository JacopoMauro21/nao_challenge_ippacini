# Choregraphe simplified export in Python.
from naoqi import ALProxy
import sys


def main(robotIP, port):
    names = list()
    times = list()
    keys = list()

    names.append("RHipRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,-0.2,-0.4,-0.5,-0.5,-0.6,-0.5,-0.6,-0.5,-0.6])
    names.append("RHipYawPitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([-3,-3,-3,-3,-3,-3,-3,-3,-3,-3])
    names.append("LHipRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,0.1,0.2,0.2,0.2,0.3,0.2,0.3,0.2,0.3])



    # names.append("RShoulderPitch")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([0,0,0,-1,-1,-1,-1,-1,-1,-1])
    names.append("RShoulderRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,-0.6,-0.8,-0.8,-1,-1,-1,-1.1,-1,-1.1])
    names.append("RElbowRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,-0.6,-2,-2.5,-3,-3,-3,-3,-3,-3])
    # names.append("RElbowYaw")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([0, 0, 0,0,0,0,0,0,0,0])
    names.append("RHand")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([1,1,1,1,1,1,1,1,1,1])
    # names.append("RWristYaw")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([0,0,0,0,0,0,0,0,0,0])

    # names.append("LShoulderPitch")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([-2,-2,-2,-2,-2,-2,-2,-2,-2,-2])
    # # names.append("LShoulderRoll")
    # # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # # keys.append([1,1,1,1,1,1,1,1,1,1])
    # # names.append("LElbowRoll")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([0,0.6,2,2.5,3,3,3,3,3,3])
    # names.append("LElbowYaw")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([-4,-4,-4,-4,-4,-4,-4,-4,-4,-4])
    names.append("LHand")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([1,1,1,1,1,1,1,1,1,1])
    names.append("LWristYaw")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([4,4,4,4,4,4,4,4,4,4])
    names.append("LShoulderPitch")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,-0.6,-1,-1.3,-1.5,-1.5,-1.5,-1.5,-1.5,-1.5])
    names.append("LShoulderRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([0,0.2,0.5,0.9,1,1.1,1,1.1,1,1.1])
    names.append("LElbowRoll")
    times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    keys.append([3,3,3,3,3,3,3,3,3,3])


    # names.append("RKneePitch")
    # times.append([1, 1.66667, 3, 3.53333, 4.06667, 5.26667, 5.93333, 7.26667, 7.8, 8.33333])
    # keys.append([3,3,3,3,3,3,3,3,3,3])

    names.append("HeadYaw")
    times.append([1, 3, 4.06667, 5.26667, 7.26667, 8.33333])
    keys.append([1,1,1,1.2,1.2,1.3])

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
