"""
CapitalizePrefixDialog
Diàleg modal per demanar un prefix i aplicar la funció de majúscula després del prefix als fitxers seleccionats.
"""
import tkinter as tk
from tkinter import ttk

class CapitalizePrefixDialog(tk.Toplevel):
    def __init__(self, master, on_ok):
        super().__init__(master)
        self.title("Majúscula després de prefix")
        self.resizable(False, False)
        self._setup_ui()
        self.on_ok = on_ok

    def _setup_ui(self):
        self.label = ttk.Label(self, text="Prefix:")
        self.label.grid(row=0, column=0, padx=10, pady=10)
        self.entry = ttk.Entry(self)
        self.entry.grid(row=0, column=1, padx=10, pady=10)
        self.button = ttk.Button(self, text="OK", command=self._ok)
        self.button.grid(row=1, column=0, columnspan=2, pady=10)
        self.entry.focus_set()
        self.bind('<Return>', lambda e: self._ok())

    def _ok(self):
        prefix = self.entry.get()
        self.on_ok(prefix)
        self.destroy()
