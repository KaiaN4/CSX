doorsrooms1 = input()
doorsrooms = doorsrooms1.split()
rooms = int(doorsrooms[0])
doors = int(doorsrooms[1])
doorA = []
doorB = []
doorAsuccess = []
doorBsuccess = []
clearance = []
locked_doors = 0

for i in range(doors):
    clearance_doors = input().split()
    doorA.append(clearance_doors[0])
    doorB.append(clearance_doors[1])
    clearance.append(clearance_doors[2])
    if abs(int(doorA[i])-int(doorB[i]))<=int(clearance[i]):
        (doorAsuccess).append(doorA[i])
        (doorA).remove(doorA[i])
        (doorA).append(0)
        (doorBsuccess).append(doorB[i])
        (doorB).remove(doorB[i])
        (doorB).append(0)
    elif doorA and doorB in doorAsuccess:
        locked_doors+=0
    elif doorB and doorA in doorBsuccess:
        locked_doors+=0
    elif abs(int(doorA[i])-int(doorB[i]))>int(clearance[i]):
        locked_doors+=1
if locked_doors == 0:
    locked_doors+=1
print(locked_doors)