# 내가 좋아하는 음식 선택
# 체크박스 : 여러개 동시 선택
# 라디오 버튼 : 하나만 선택
# 두가지 이용해서 화면에 항목을 띄우고 사용자가 선택한 결과를 확인하는 프로그램 작성

import tkinter as tk

def show_result():
  main_dish = "불고기" if food.get() == 1 else "쭈꾸미 볶음"
  side_var = []





  label_check.config(text =f"메인 {main_dish}/반찬{side}")

root = tk.Tk()

label2 = tk.Label(text="메인 메뉴를 선택하세요")
label2.pack(padx=20,pady=20)

food = tk.IntVar(value=1)
tk.Radiobutton(root, text="불고기",variable = food, value=1, padx=10, pady=10).pack()
tk.Radiobutton(root, text="쭈꾸미볶음",variable = food, value=2, padx=10, pady=10).pack()

label1 = tk.Label(text="반찬을 선택하세요")
label1.pack(padx=20,pady=20)

side_var1 =tk.BooleanVar()
check1 = tk.Checkbutton(root, text="배추김치", variable = side_var1, cursor="hand2")
side_var2 =tk.BooleanVar()
check2 = tk.Checkbutton(root, text="진미채", variable = side_var2, cursor="hand2")
side_var3 =tk.BooleanVar()
check3 = tk.Checkbutton(root, text="오이소박이",variable = side_var3, cursor="hand2")

check1.pack(padx=10, pady=10)
check2.pack(padx=10, pady=10)
check3.pack(padx=10, pady=10)

label_check = tk.Label(root, text="선택 하세요")
label_check.pack(padx=10)


button = tk.Button(root, text= "선택완료", cursor="hand2", bg = "lightgray", command = show_result )
button.pack(padx=20,pady=20)

root.mainloop()