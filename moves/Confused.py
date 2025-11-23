# Choregraphe simplified export in Python.
from naoqi import ALProxy
import sys


def main(robotIP, port):
    names = list()
    times = list()
    keys = list()

    names.append("HeadPitch")
    times.append([0.8, 1.56, 2.24, 2.8, 3.48, 4.6])
    keys.append([3,3,3,3,3,3])

    names.append("HeadYaw")
    times.append([0.8, 1.56, 2.24, 2.8, 3.48, 4.6])
    keys.append([-0.1, 0.1, -0.1, 0.1, -0.1, 0.1])


    names.append("LShoulderPitch")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([-0.2, -0.2, -0.2, -0.2, -0.2, -0.2])
    names.append("LShoulderRoll")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([0.5,  0.5,0.5,0.5,0.5,0.5])
    names.append("LElbowRoll")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([-2.5,-2.5,-2.5,-2.5,-2.5,-2.5])
    names.append("LElbowYaw")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([-0.5, -0.5, -0.5,-0.5,-0.5,-0.5])
    names.append("LHand")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([1,  1,1,1,1,1])
    names.append("LWristYaw")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([ -2, -2,-2,-2,-2,-2])
    # names.append("LKneePitch")
    # times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    # keys.append([0.5, 0.5,0.5,0.5,0.5,0.5])

    names.append("RShoulderPitch")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([-0.2, -0.2,-0.2,-0.2,-0.2,-0.2])
    names.append("RShoulderRoll")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([-0.5,-0.5,-0.5,-0.5,-0.5,-0.5])
    names.append("RElbowRoll")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([2.5,2.5,2.5,2.5,2.5,2.5])
    names.append("RElbowYaw")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([0.5, 0.5,0.5,0.5,0.5,0.5])
    names.append("RHand")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([1,  1,1,1,1,1])
    names.append("RWristYaw")
    times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    keys.append([2, 2,2, 2,2,2])
    # names.append("RKneePitch")
    # times.append([0.72, 1.48, 2.16, 2.72, 3.4, 4.52])
    # keys.append([0.5, 0.5,0.5,0.5,0.5,0.5])

    try:
        ttsProxy = ALProxy("ALTextToSpeech", robotIP, port)
        ttsProxy.say("I don't know what I feel")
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
