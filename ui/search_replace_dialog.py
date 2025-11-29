"""
SearchReplaceDialog
Diàleg modal per buscar i substituir text en fitxers seleccionats.
"""
import tkinter as tk
from tkinter import ttk, messagebox
import os

class SearchReplaceDialog(tk.Toplevel):
    """
    Diàleg modal per buscar i substituir text en fitxers seleccionats.
    """
    def __init__(self, master, files):
        super().__init__(master)
        self.title("Buscar i substituir")
        self.files = files
        self._setup_ui()

    def _setup_ui(self):
        self.label_search = ttk.Label(self, text="Text a buscar:")
        self.label_search.grid(row=0, column=0, padx=5, pady=5)
        self.entry_search = ttk.Entry(self)
        self.entry_search.grid(row=0, column=1, padx=5, pady=5)

        self.label_replace = ttk.Label(self, text="Text a substituir:")
        self.label_replace.grid(row=1, column=0, padx=5, pady=5)
        self.entry_replace = ttk.Entry(self)
        self.entry_replace.grid(row=1, column=1, padx=5, pady=5)

        self.button_run = ttk.Button(self, text="Executar", command=self._run)
        self.button_run.grid(row=2, column=0, columnspan=2, pady=10)

    def _run(self):
        search_text = self.entry_search.get()
        replace_text = self.entry_replace.get()
        count = 0
        for f in self.files:
            dir_name = os.path.dirname(f)
            base_name = os.path.basename(f)
            new_name = base_name.replace(search_text, replace_text)
            if new_name != base_name:
                new_path = os.path.join(dir_name, new_name)
                try:
                    os.rename(f, new_path)
                    count += 1
                except Exception:
                    pass
        messagebox.showinfo("Resultat", f"S'han reanomenat {count} fitxers.")
        self.destroy()
