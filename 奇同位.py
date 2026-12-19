#一個整數 xx ≥ 0 的 2 進位表示法中,若 1 的個數加起來是奇數,則 x 稱為奇
#同位(odd parity),否則稱為偶同位(even parity)。例如 x = 8 = 1000(2) 是
#奇同位,而 x = 10 = 1010(2) 是偶同位。
#輸入:第一行輸入整數 k 代表有 k 組測資,1≤ k ≤100,接下來有 k 行,每一
#行輸入一個整數xx,0 ≤ xx ≤ 263。
#輸出:輸出 k 行,若 x 是奇同位,則輸出“x: YES”,否則輸出“x: NO”。
#輸入範例: 輸出範例:
#3 
#8     8: YES
#10    10: NO
#1234  1234: YES

# 讀取第一行的測資筆數 k
N = int(input())

for i in range(N):
    x = int(input())
    
    # 將 x 轉成二進位字串，並計算 '1' 的個數
    count = bin(x).count('1')
    
    # 判斷 1 的個數是否為奇數
    if count % 2 == 1:
        print(f"{x}: YES")
    else:
        print(f"{x}: NO")