import string

from naoqi import ALProxy
import sys
import time
import os

def main(robotIP, port):

    MUSIC_FOLDER = "music"
    MUSIC_FILE = "How_will_I_know.wav"
    project_root = os.path.dirname(os.path.abspath(__file__))
    absolute_path = os.path.join(project_root, MUSIC_FOLDER, MUSIC_FILE)
    print "Tentativo di riprodurre il file: %s" % absolute_path

    try:
        aup = ALProxy("ALAudioPlayer", robotIP, port)
        aup.post.playFile(absolute_path)

    except Exception as e:
        print "Errore nella riproduzione audio:", e

if __name__ == "__main__":
	robotIP = "127.0.0.1"
	port = 9559

	if len(sys.argv) <= 1:
		print "(robotIP default: 127.0.0.1)"
	elif len(sys.argv) <= 2:
		robotIP = sys.argv[1]
	else:
		port = int(sys.argv[2])
		robotIP = sys.argv[1]

	main(robotIP, port)