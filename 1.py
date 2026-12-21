N =eval(input(''))
for i in range(N):
    NOL =eval(input())
    Target =eval(input())
    LS =input('').split(' ')
    for x in range(NOL-1):
        for y in range(1,NOL):
            CT =int(LS[x])+int(LS[y])
            if CT == Target:
                print(f'{x} {y}')
                break
