#正式的英文姓名可以分成名(first name), 中間名(middle name)及(last
#name)三個部份。正式的書寫格式有四種:
#(a).第一種是如:Ernest Miller Hemingway 名在前姓在後的寫法。
#(Hemingway 為姓,Ernest 為名,Miller 是中間名)
#(b).第二種是如:Hemingway, Ernest Miller 姓在前名在後的寫法。
#(c).第三、四種則是省略中間名的寫法,如 Ernest Hemingway 或 Hemingway,
#Ernest。
#請寫一個程式來辨認並輸出英文姓名的名與姓。
#輸入格式:
#第一行輸入 N 代表測試資料中姓名的數量。之後的每一行都是一行姓名資料。
#輸出格式:
#請輸出姓名資料的 F=名 L=姓
#範例
#輸入範例: 輸出範例:
#4 
#Ernest Miller Hemingway        F=Ernest L=Hemingway
#Hawking, Stephen               F=Stephen L=Hawking
#Rowling, Joanne Kathleen       F=Kathleen L=Rowling
#William Shakespeare            F=William L=Shakespeare

N = int(input())
for i in range(N):
    name = input().strip()
    
    # 情況一：有逗號，代表是「姓, 名 [中間名]」
    if ',' in name:
        # 用逗號切開成 [姓, 名(可能含中間名)]
        last_part, first_part = name.split(',')
        last_name = last_part.strip()
        
        # 把逗號後面的部分用空白切開
        first_parts = first_part.split()
        # 如果有兩個詞（名 中間名），依照範例輸出取最後一個（或一般情況取第一個）
        first_name = first_parts[-1]
        
    # 情況二：沒有逗號，代表是「名 [中間名] 姓」
    else:
        parts = name.split()
        first_name = parts[0]   # 第一個詞是名
        last_name = parts[-1]   # 最後一個詞是姓
        
    print(f"F={first_name} L={last_name}")