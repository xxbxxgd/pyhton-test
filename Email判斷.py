#請設計一個程式判斷使用者輸入的電子郵件網址(email)是否符合正確格式,而
#格式判斷的條件如下:
#1. 字串中必須包含@符號。
#2. 字串中必須包含 . 符號。
#3. @符號之前必須文字或數字。
#4. . 符號必須在@符號之後。
#輸入字串符合條件時,則顯示 True,反之則顯示 False;若輸入字串為 0 時,
#則離開程式。
#輸入範例 輸出範例 範例解釋說明
# abc@gmail.com                  True
# Hello.gmail@com                False 違反條件 4
# @gmail.com                     False 違反條件 3
# gamil                          False 違反條件 1
# 0                              結束程式


while True:
    email = input().strip()
    if email == '0':
        break
        
    # 找出 '@' 和 '.' 的索引位置（找不到會回傳 -1）
    A = email.find('@')
    POINT = email.find('.')
    
    # 依序檢查題目的 4 個條件
    cond1 = (A != -1)           # 條件 1：必須包含 @
    cond2 = (POINT != -1)          # 條件 2：必須包含 .
    cond3 = (A > 0)             # 條件 3：@ 之前必須有文字或數字（索引大於 0）
    cond4 = (POINT > A)       # 條件 4：. 必須在 @ 之後
    
    if cond1 and cond2 and cond3 and cond4:
        print("True")
    else:
        print("False")