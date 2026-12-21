#輸入二值 (a,b),a>0、 b>0,找出最大的 n 值,使得 a^n≤b。
#輸入格式:
#第一行輸入整數 k 代表有 k 組測資,1 ≤ k ≤ 100,接下來有 k 行,每一行輸
#入一組 a 和 b(以一空格隔開)。
#輸出格式:
#輸出 k 行,每一行輸出 n。
#輸入範例: 輸出範例:
#4 
#2 1023   9
#2 1024   10
#3 87     4
#7 50     2

N = eval(input())
for i in range(N):
    a, b = map(int, input().split())
    
    n = 0
    value = 1  # 代表 a^0 = 1
    
    # 只要下一次乘以 a 還小於等於 b，就把 n 加 1
    while value * a <= b:
        value *= a
        n += 1
        
    print(n)