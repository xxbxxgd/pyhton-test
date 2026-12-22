
N =eval(input())
for i in range(N):
    p=[0]*101
    for _ in range(2):
        while True:
            e,f =map(int, input().split())
            p[e]+=f
            if e ==0:
                break
    term =[]
    for e in range(100,-1,-1):
        if p[e]!=0:
            if e ==0:
                term.append(f'{p[e]}')
            else:
                term.append(f'{p[e]}x^{e}')
    print('+'.join(term) if term else '0')

        
    
