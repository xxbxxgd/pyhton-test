import math

N = int(input())  # 讀取測資筆數

for i in range(N):
    # 依序讀取 6 列，每列一個數字
    x1 = float(input())
    y1 = float(input())
    x2 = float(input())
    y2 = float(input())
    x3 = float(input())
    y3 = float(input())
    
    # 計算三邊長 a, b, c
    a = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    b = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)
    c = math.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)
    
    # 計算半周長 s
    s = (a + b + c) / 2
    
    # 套用海龍公式計算面積（使用 max(0, ...) 避免浮點數誤差產生極小負數導致開根號報錯）
    area = math.sqrt(max(0.0, s * (s - a) * (s - b) * (s - c)))
    
    print(f"{area:.3f}")