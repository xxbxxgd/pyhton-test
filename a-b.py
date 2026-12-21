#By user input two numbers a and b, a simple mathematical problem is
#a-b. Then the ceiling function is the function that takes an integer
#number of a-b (i.e., that is greater than or equal to the input
#numbers of (a-b)).
#輸入格式:
#第一列輸入整數 k 代表有 k 組測資,接下來輸入共 k 列,每一列輸入二個數 a,
#b(a 和 b 以 Enter 隔開)。
#輸出格式:
#輸出 k 列,每一列輸出 a 和 b 相加的整數。
#輸入範例 輸出範例
#3
#-1.7
#-31.9     31
#-32.9
#32.8      -65
#4.3
#20.2      -15
import math

k = int(input())
for _ in range(k):
    a = float(input())
    b = float(input())
    result = math.ceil(a - b)
    print(result)