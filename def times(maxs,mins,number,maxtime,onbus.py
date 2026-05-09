def times(maxs,mins,number,maxtime,onbustime,maxweight,bottom,bus):
    maxs += int(maxtime[number]) + int(onbustime[number])
    mins += int(onbustime[number])
    maxweight += int(maxtime[number])
    bottom * int(maxtime[number])
    
    return maxs,mins,maxweight, bottom

def main():
    maxtime = []
    onbustimes = []
    maxs=0
    mins=0
    maxweigth = 0
    bottom= 1

    in1 = input()
    in1s = in1.split()
    bus = int(in1s[0])
    timetoparty = int(in1s[1])

    for i in range(bus):
        twoins = input()
        twoin = twoins.split()
        btw_bus = twoin[0]
        timeonbus = twoin[1]
        maxtime.append(btw_bus)
        onbustimes.append(timeonbus)
    
    for i in range(bus):
        nmaxs, nmins,maxweigth,bottom = times(maxs,mins,i,maxtime,onbustimes,maxweigth,bottom,bus)
   
    bottoms = bottom *2
    top= int(nmins)*int(bus) + int(bus) + int(bottom) + int(timeonbus)
    print(top/bottoms)


main()

