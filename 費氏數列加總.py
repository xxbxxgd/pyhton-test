N = int(input())

for _ in range(N):
    n = int(input())
    
    # 計算 F_n 與 F_(n+1)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
        
    # 迴圈結束後，a 就是 F_n，b 就是 F_(n+1)
    print(a * b)