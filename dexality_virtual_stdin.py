import tkinter as tk
import pyperclip

active_window = None

class DVSD_CLASS(tk.Toplevel):
    def __init__(self, mydexality):
        super().__init__(mydexality)

        global active_window
        active_window = self

        self.title("DVSD")
        self.geometry("240x20")

        self.stdin_field = tk.Entry(self)
        self.stdin_field.place(x=0, y=0)
        self.copy_func = tk.Button(self, text="Копировать", command=lambda: pyperclip.copy(self.stdin_field.get()))
        self.copy_func.place(x=140)

def get_text():
    if active_window is not None and active_window.winfo_exists():
        return active_window.stdin_field.get()
    return ""