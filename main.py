# main.py
import tkinter as tk
from app.ui import MainApp

if __name__ == "__main__":
    root = tk.Tk()
    # Define ícone da janela (formato .ico funciona melhor no Windows, mas .png serve para o interno)
    # root.iconbitmap("assets/icon.ico") 
    app = MainApp(root)
    root.mainloop()