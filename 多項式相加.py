N = int(input())

for _ in range(N):
    p = [0] * 101  # 建立索引 0~100 的串列，存放各冪次的係數
    
    # 連續讀取兩個多項式
    for _ in range(2):
        while True:
            e, f = map(int, input().split())
            p[e] += f
            if e == 0:  # 遇到 0 冪次代表該多項式輸入結束
                break
                
    # 從最高冪次 (100) 往最低冪次 (0) 組合輸出字串
    term = []
    for e in range(100, -1, -1):
        if p[e] != 0:
            if e == 0:
                term.append(f"{p[e]}")
            else:
                term.append(f"{p[e]}x^{e}")
                
    # 用 '+' 連接所有項次；如果全部係數都是 0，就印出 '0'
    print("+".join(term) if term else "0")