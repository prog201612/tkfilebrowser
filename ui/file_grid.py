"""
FileGrid
Widget de taula de fitxers amb selecció múltiple.
"""
import os
import tkinter as tk
from tkinter import ttk
from datetime import datetime

class FileGrid(ttk.Treeview):
    """
    Taula de fitxers amb selecció múltiple. Mostra nom, mida, tipus i data de modificació.
    """

    @staticmethod
    def _human_readable_size(size_bytes):
        """
        Converteix bytes a la unitat més adequada amb decimals.
        """
        units = ['B', 'KB', 'MB', 'GB', 'TB']
        size = float(size_bytes)
        for unit in units:
            if size < 1024.0 or unit == units[-1]:
                return f"{size:.2f} {unit}"
            size /= 1024.0
            
    def __init__(self, master, on_select=None):
        columns = ('name', 'size', 'type', 'modified')
        super().__init__(master, columns=columns, show='headings', selectmode='extended')
        self.on_select = on_select
        self._setup_columns()
        self.bind('<<TreeviewSelect>>', self._on_select)
        self.files = []
        self.selected_files = set()

    def _setup_columns(self):
        self.heading('name', text='Nom', command=lambda: self._sort_by('name'))
        self.heading('size', text='Mida', command=lambda: self._sort_by('size'))
        self.heading('type', text='Tipus', command=lambda: self._sort_by('type'))
        self.heading('modified', text='Modificació', command=lambda: self._sort_by('modified'))
        self.column('name', width=200)
        self.column('size', width=80, anchor='e')
        self.column('type', width=80)
        self.column('modified', width=150)
        self._sort_reverse = False
        self._sort_column = None

    def _sort_by(self, col):
        """
        Ordena les files pel valor de la columna seleccionada.
        """
        data = [(self.set(iid, col), iid) for iid in self.get_children('')]
        if col == 'size':
            def parse_size(s):
                try:
                    num, unit = s.split()
                    factor = {'B':1, 'KB':1024, 'MB':1024**2, 'GB':1024**3, 'TB':1024**4}
                    return float(num) * factor.get(unit, 1)
                except Exception:
                    return 0
            data.sort(key=lambda t: parse_size(t[0]), reverse=self._sort_reverse)
        elif col == 'modified':
            data.sort(key=lambda t: t[0], reverse=self._sort_reverse)
        else:
            data.sort(key=lambda t: t[0].lower(), reverse=self._sort_reverse)
        for idx, (val, iid) in enumerate(data):
            self.move(iid, '', idx)
        self._sort_reverse = not self._sort_reverse
        self._sort_column = col

    def show_files(self, directory, keep_selection=False):
        self.files = []
        self.delete(*self.get_children())
        try:
            for name in os.listdir(directory):
                full_path = os.path.join(directory, name)
                if os.path.isfile(full_path):
                    stat = os.stat(full_path)
                    size = stat.st_size
                    size_str = self._human_readable_size(size)
                    ext = os.path.splitext(name)[1][1:] or 'fitxer'
                    mtime = datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M')
                    self.files.append(full_path)
                    iid = self.insert('', 'end', values=(name, size_str, ext, mtime))
                    if keep_selection and full_path in self.selected_files:
                        self.selection_add(iid)
        except Exception:
            pass

    def get_selected_files(self):
        selected = []
        for iid in self.selection():
            idx = self.index(iid)
            if idx < len(self.files):
                selected.append(self.files[idx])
        return selected

    def select_all(self):
        self.selection_set(self.get_children())
        self._update_selected_files()

    def add_all(self):
        for iid in self.get_children():
            self.selection_add(iid)
        self._update_selected_files()

    def deselect_all(self):
        self.selection_remove(self.get_children())
        self._update_selected_files()

    def _on_select(self, event):
        self._update_selected_files()
        if self.on_select:
            self.on_select(self.get_selected_files())

    def _update_selected_files(self):
        self.selected_files = set(self.get_selected_files())
