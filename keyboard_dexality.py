import tkinter as tk
import keyboard_dexality_handler as kdh

class VirtualKeyboard(tk.Toplevel):
    def __init__(self, my_dexality):
        super().__init__(my_dexality)
        self.title("Dexality tool (beta)")
        self.geometry("600x100") 
        self.resizable(width=False, height=False)
        i = 0

        self.geted_text = ""
        self.enter_pressed = False

        self.keyboard_label = tk.Label(self, text="Введенный текст: ")
        self.keyboard_label.place(x=10, y=80)

        self.keyboard = ["a", "b", "c", "d", "e", "f", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]

        for key in self.keyboard:
            i += 30
            btn = tk.Button(self, text=key)
            btn.place(x=i, y=10)
            btn.bind("<Button-1>", lambda event, k=key: kdh.getkey(k, self))

        i += 30
        Backspace_btn = tk.Button(self, text="Backspace")
        Backspace_btn.bind('<Button-1>', lambda event: kdh.delchar(self))
        Backspace_btn.place(x=i, y=10)

