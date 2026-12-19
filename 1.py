N =eval(input(''))
for i in range(N):
    LS =input('').split(' ')
    CT =0
    for x in range(len(LS)):
        SLS =len(LS[x])
        if SLS >= 10:
            CT+=1
    print(CT)