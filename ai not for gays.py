import tkinter as tk
from tkinter import messagebox, simpledialog
import random

def get_query():
    root_input = tk.Tk()
    root_input.withdraw()
    query = simpledialog.askstring("ИИ для натуралов", "Введите ваш запрос:")
    root_input.destroy()
    if query is None:
        query = ""
    return query

query = get_query()

def create_main_window():
    global root, no_button
    root = tk.Tk()
    root.title("Подтверждение")
    root.geometry("300x150")

    root.resizable(False, False)

    label = tk.Label(root, text=f"Вы гей?", font=("Arial", 12))
    label.pack(pady=20)

    yes_button = tk.Button(root, text="Да", command=on_yes_click, width=10)
    yes_button.pack(side="left", padx=20)
    
    no_button = tk.Button(root, text="Нет", width=10)
    no_button.pack(side="right", padx=20)
    
    no_button.bind("<Enter>", on_mouse_enter)
    

    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    root.mainloop()

def on_yes_click():
    root.destroy()
    messagebox.showinfo("Я так и знал", "Я так и знал")
    print(f"Я так и знал!")

def on_mouse_enter(event):
    x = random.randint(0, 250)
    y = random.randint(50, 120)
    x = min(max(x, 0), 250)
    y = min(max(y, 50), 120)
    no_button.place(x=x, y=y)
    root.after(50, lambda: on_mouse_enter(event) if no_button.winfo_ismapped() else None)

def on_closing():
    root.destroy() 
    root.after(100, create_main_window)

create_main_window()