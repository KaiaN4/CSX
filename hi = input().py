def max_times(min1, min2, number, max_time,maxweight):
    maxtime = int(maxweight[number]) + int(max_time[number])
    mintime = int(maxweight[number])
    min1 += maxtime
    min2 += mintime
    return min1, min2

def main():
    r = []
    min1 =0 
    min2 = 0
    max_time = []
    maxweight =[]
    numbus = int(input())

    for i in range(numbus):
        bus = (input())
        busses = bus.split()
        max_time.append(busses[0])
        maxweight.append(busses[1])
        r.append(busses)


    for i in range(numbus):
        min1, min2 = max_times(min1,min2,i, max_time,maxweight)

    print(min2, min1)

main()


