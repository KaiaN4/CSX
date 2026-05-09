numbers=[]

teachers = int(input())

for i in range(teachers):
    size = int(input())
    numbers.append(size)

for i in range(teachers):
    size = numbers[i]
    cards = size*size-size
    print(cards)