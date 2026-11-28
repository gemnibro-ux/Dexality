def getkey(key, app):
    app.geted_text += key
    app.keyboard_label.config(text=f"Введенный текст: {app.geted_text}")

def delchar(app):
    app.geted_text = app.geted_text[:-1]
    app.keyboard_label.config(text=f"Введенный текст: {app.geted_text}")