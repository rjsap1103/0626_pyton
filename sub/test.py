# 섭씨를 화씨로 변경하는 프로그램
# 사용자가 섭씨온도 입력 -> 변환버튼 클릭 -> 화씨 온도로 계산 출력
# 요구사항 - 숫자 입력 entry 위젯, 변환 버튼 누르면 섭씨 * 9/5+32 = 화씨 출력
# 계산된 결과는 Label을 통해 출력


import tkinter as tk



def change_tem():
  cel = float(entry.get())*(9/5)+32
  label.configure(text=f"화씨로 변환시 {cel}입니다.")

root = tk.Tk()

root.title("온도 변환기")
root.geometry("400x200")
entry = tk.Entry(root)
entry.pack(padx=10, pady=10)

label = tk.Label(root, text="")
label.pack(padx=10, pady=10)

button = tk.Button(root, text="변환", command= change_tem, cursor="hand2",width=20)
button.pack(padx=10, pady=10)




root.mainloop()