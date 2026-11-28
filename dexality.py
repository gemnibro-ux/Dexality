import tkinter as tk
from PIL import Image, ImageTk
import dexality_engine
from tkinter import font
import pyglet
import keyboard_dexality
from tkinter import messagebox, filedialog

pyglet.options['win32_gdi_font'] = True
org_menlo = pyglet.font.add_file("assets/Menlo.otf")

with open("base.dxa", "r", encoding="UTF-8") as f:
    code = f.read()

def run_vm():
    output_text.config(state="normal")
    code = input_text.get("1.0", tk.END)
    vm.execute(code)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, vm.output)
    output_text.config(state="disabled")

def clear_console():
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")

def dex_vir_keyboard():
    keyboard_dexality.VirtualKeyboard(window)

def openfile():
    filepath = filedialog.askopenfilename(
        title="Выберите файл",
        filetypes=[
            ("Dexality Assembly", "*.dxa")
        ]
    )

    if filepath:
        with open(filepath, "r", encoding="UTF-8") as f:
            input_text.delete(1.0, tk.END)
            input_text.insert(1.0, f.read())

def opendemo(demo):
    with open(demo, "r", encoding="UTF-8") as f:
        input_text.delete(1.0, tk.END)
        input_text.insert(1.0, f.read())

vm = dexality_engine.VirtualMachine()
window = tk.Tk()
window.title("Dexality")
window.geometry("700x500")
window.iconbitmap("assets/icon.ico")
window.resizable(width=False, height=False)
mainmenu = tk.Menu(window)
window.config(menu=mainmenu)

filemenu = tk.Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть...", command=openfile)
filemenu.add_command(label="Новый", command="")
filemenu.add_command(label="Сохранить...")
filemenu.add_separator()
filemenu.add_command(label="Выход", command=window.destroy)

demomenu = tk.Menu(mainmenu, tearoff=0)
demomenu.add_command(label="Basic", command=lambda demo="base.dxa": opendemo(demo))
demomenu.add_command(label="Boom", command=lambda demo="boom.dxa": opendemo(demo))
demomenu.add_command(label="Counting", command=lambda demo="counttemplate.dxa": opendemo(demo))

icon_original = Image.open("assets/icon.png")
icon_tk = ImageTk.PhotoImage(icon_original)
icon = tk.Label(window, image=icon_tk, height="30", width="30")

icon.place(x=5, y=5)

input_text = tk.Text(window, height=15, width=500, font=("Menlo", 10))
input_text.insert(1.0, code)
input_text.place(x=0, y=40)

tk.Button(window, text="▶ Запуск", command=run_vm, bg="#009920", relief="flat", fg="white").place(x=540, y=5)
tk.Button(window, text="🧹 Очистить", command=clear_console, bg="red", relief="flat", fg="white").place(x=610, y=5)
tk.Button(window, text="⌨ клавиатура", command=dex_vir_keyboard, bg="blue", relief="flat", fg="white").place(x=420, y=5)
tk.Button(window, text="Принять", command=lambda title="Пока что не работает", decription="пока что эта функция в разработке": messagebox.showinfo(title, decription), bg="blue", relief="groove", fg="white").place(x=360, y=5)

menlo = font.Font(window, font=org_menlo, size=12)
tk.Label(window, text="Результат:").place(x=0, y=300)
output_text = tk.Text(window, height=9.2, width=500, font=("Menlo", 10), wrap="char")
output_text.config(state="disabled")
output_text.place(x=0, y=330)

mainmenu.add_cascade(label="Файл", menu=filemenu)
mainmenu.add_cascade(label="Демки", menu=demomenu)
window.mainloop()