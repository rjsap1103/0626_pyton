import tkinter as tk

root = tk.Tk()
root.geometry("400x120")

# 1. 메뉴바 생성 (먼저 만들어야 합니다)
menubar = tk.Menu(root)

# 2. 메뉴바를 창에 먼저 부착 (7번을 위로 올림)
root.config(menu=menubar)

# 3. 하위 메뉴 객체들 생성
file_menu = tk.Menu(menubar, tearoff=0)
edit_menu = tk.Menu(menubar, tearoff=0)
view_menu = tk.Menu(menubar, tearoff=0)

# 4. 각 메뉴에 항목 추가
file_menu.add_command(label="열기", command=lambda: print("열기"))
file_menu.add_separator()
file_menu.add_command(label="종료", command=root.destroy)

edit_menu.add_command(label="찾기")
edit_menu.add_separator()
edit_menu.add_command(label="바꾸기")

view_menu.add_command(label="기본")
view_menu.add_separator()
view_menu.add_command(label="확대")
view_menu.add_separator()
view_menu.add_command(label="축소")

# 5. 메뉴바에 각 카테고리 연결
menubar.add_cascade(label="파일", menu=file_menu)
menubar.add_cascade(label="편집", menu=edit_menu)
menubar.add_cascade(label="보기", menu=view_menu)

root.mainloop()