"""
main.py
Programa principal del navegador de fitxers amb Tkinter i ttk.
"""

import tkinter as tk
from tkinter import ttk
from ui.main_window import MainWindow

def main():
    root = tk.Tk()
    root.title("Navegador de fitxers")
    app = MainWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()
