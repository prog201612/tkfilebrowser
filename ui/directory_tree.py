"""
DirectoryTree
Widget d'arbre de directoris amb càrrega lazy.
"""
import os
import tkinter as tk
from tkinter import ttk

class DirectoryTree(ttk.Treeview):
    """
    Arbre de directoris amb càrrega lazy. Mostra només directoris.
    """
    def __init__(self, master, on_select=None, start_dir=None):
        super().__init__(master)
        self.on_select = on_select
        self.start_dir = start_dir or os.path.expanduser("~")
        self.heading('#0', text='Directoris', anchor='w')
        self.column('#0', width=200, stretch=True)  # Permet redimensionar la columna
        self.bind('<<TreeviewOpen>>', self._on_open)
        self.bind('<<TreeviewSelect>>', self._on_select)
        self._populate_root()

    def _populate_root(self):
        self.delete(*self.get_children())
        root_node = self.insert('', 'end', text=self.start_dir, open=False, values=[self.start_dir])
        self._populate_node(root_node, self.start_dir)

    def _populate_node(self, node, path):
        self.delete(*self.get_children(node))
        try:
            for name in os.listdir(path):
                full_path = os.path.join(path, name)
                if os.path.isdir(full_path):
                    child = self.insert(node, 'end', text=name, values=[full_path])
                    # Afegim un node fictici per lazy loading
                    self.insert(child, 'end')
        except Exception:
            pass

    def _on_open(self, event):
        node = self.focus()
        path = self.item(node, 'values')[0]
        self._populate_node(node, path)

    def _on_select(self, event):
        node = self.focus()
        path = self.item(node, 'values')[0] # Obtenim el camí del node seleccionat
        if self.on_select:
            self.on_select(path)

    def set_start_dir(self, path):
        self.start_dir = path
        self._populate_root()
