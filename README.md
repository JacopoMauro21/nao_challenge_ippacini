# NAO Challenge 2025
###### Master of Artificial Intelligence - Fundamentals of Artificial Intelligence and Knowledge Representation

**Team:** I'pacini

**Team components:**

Emanuele Atrei - emanuele.atrei@studio.unibo.it - 0001194585

Jacopo Mauro - jacopo.mauro4@studio.unibo.it - Non ho ancora una matricola perché mi laureo il 4 dicembre

### Files
- aima = folder containing aima's library files
- moves = folder containing the file of the dance moves
- music/How_will_I_know.waw
- NAO Challenge 2025 - presentation
- planning_choreography.py
- play_music.py
- README
- I'pacini_choreography.mp4
- requirements.txt

### Execution
- Install python2.7 and python3.7 on your OS. Download the sdk from the official Naoqi site. Create a new
- project (we did it on PyCharm so the virtual environment was already setted) with python 3.7 as default.
- Set the PYTHONPATH in the project settings with the downloaded sdk. Install the packages of requirements.txt
- Open Choregraphe (downloaded from the official site) in order to simulate NAO
- Copy the IP and the PORT of the simulated NAO (usually it's the loopback address with 9559 port)
- Launch the script 
`$ python3.7 planning_choreography.py <nao_ip> <nao_port>`

#### Mandatory moves
1. Confused
2. HandsToChest
3. HandsToMouth

#### Intermediate moves
1. Arabesque
2. BothSidesToChest
3. Bow
4. FullFlower
5. Hello
6. LFlower
7. LSideToChestShort
8. RFlower
9. RSideToChestShort


