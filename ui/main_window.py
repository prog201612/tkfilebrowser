"""
MainWindow
Classe principal de la interfície d'usuari.
"""
import os
import sys
import subprocess

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from .directory_tree import DirectoryTree
from .file_grid import FileGrid
from .selection_manager import SelectionManager
from .file_actions import FileActions
from .search_replace_dialog import SearchReplaceDialog
from .filesystem_watcher import FileSystemWatcher

class MainWindow:
    """
    Classe que construeix la finestra principal del navegador de fitxers.
    Gestiona la disposició de l'arbre de directoris, la taula de fitxers i el panell inferior.
    """
    def __init__(self, master):
        """
        Inicialitza la finestra principal i tots els components.
        """
        self.master = master
        self.selection_manager = SelectionManager()
        self.current_dir = os.path.expanduser("~")
        self._setup_ui()
        self._setup_menu()
        self._setup_watcher()

    def _setup_ui(self):
        """
        Crea i disposa els panells principals: esquerra (arbre), dreta (taula), inferior (recompte).
        """
        # Panell principal amb separador ajustable
        self.paned_window = ttk.PanedWindow(self.master, orient=tk.HORIZONTAL)
        self.paned_window.pack(fill=tk.BOTH, expand=True)

        # Panell esquerre: arbre de directoris
        self.left_frame = ttk.Frame(self.paned_window)
        self.left_frame.pack(fill=tk.BOTH, expand=True)
        self.dir_tree = DirectoryTree(self.left_frame, on_select=self._on_dir_select, start_dir=self.current_dir)
        self.dir_tree.pack(fill=tk.BOTH, expand=True)
        self.paned_window.add(self.left_frame, weight=1)

        # Panell dret: taula de fitxers
        self.right_frame = ttk.Frame(self.paned_window)
        self.file_grid = FileGrid(self.right_frame, on_select=self._on_file_select)
        self.file_grid.pack(fill=tk.BOTH, expand=True)
        self.paned_window.add(self.right_frame, weight=3)

        # Panell inferior: recompte de fitxers seleccionats
        self.bottom_frame = ttk.Frame(self.master)
        self.bottom_frame.pack(side=tk.BOTTOM, fill=tk.X)
        self.selection_count_label = ttk.Label(self.bottom_frame, text="Fitxers seleccionats: 0")
        self.selection_count_label.pack()

    def _setup_menu(self):
        """
        Crea el menú superior amb opcions de directori, selecció i accions de fitxers.
        """
        menubar = tk.Menu(self.master)

        # Menú Directori
        dir_menu = tk.Menu(menubar, tearoff=0)
        dir_menu.add_command(label="Selecciona directori d'inici", command=self._select_start_dir)
        menubar.add_cascade(label="Directori", menu=dir_menu)

        # Menú Selecció
        sel_menu = tk.Menu(menubar, tearoff=0)
        sel_menu.add_command(label="Selecciona tots", command=self._select_all)
        sel_menu.add_command(label="Afegeix tots", command=self._add_all)
        sel_menu.add_command(label="Deselecciona tots", command=self._deselect_all)
        menubar.add_cascade(label="Selecció", menu=sel_menu)

        # Menú Accions
        act_menu = tk.Menu(menubar, tearoff=0)
        act_menu.add_command(label="Eliminar", command=self._delete_selected)
        act_menu.add_command(label="Copiar a...", command=self._copy_selected)
        act_menu.add_command(label="Moure a...", command=self._move_selected)
        act_menu.add_separator()
        act_menu.add_command(label="Obrir amb aplicació per defecte", command=self._open_selected_files)
        act_menu.add_command(label="Obre terminal al directori del primer fitxer seleccionat", command=self._open_terminal_on_first_selected_file_path)
        act_menu.add_separator()
        act_menu.add_command(label="Buscar i substituir al nom del fitxer", command=self._search_replace)
        act_menu.add_command(label="Noms de fitxer en majúscules", command=self._uppercase_selected)
        act_menu.add_command(label="Noms de fitxer en minúscules", command=self._lowercase_selected)
        act_menu.add_command(label="Majúscula després de prefix", command=self._show_capitalize_prefix_dialog)
        act_menu.add_command(label="Copia rutes completes al porta-retalls", command=self._selected_file_full_paths_to_clipboard)
        menubar.add_cascade(label="Accions", menu=act_menu)
        self.master.config(menu=menubar)

    def _open_terminal_on_first_selected_file_path(self):
        """
        Obre una terminal al directori del primer fitxer seleccionat.
        """
        files = self.selection_manager.get_selected()
        if not files:
            return
        first_file = files[0]
        dir_path = os.path.dirname(first_file)
        try:
            if os.name == 'nt':  # Windows
                subprocess.Popen(['cmd.exe', '/K', 'cd', dir_path], cwd=dir_path)
            elif os.name == 'posix':  # macOS i Linux
                if sys.platform == 'darwin':
                    subprocess.Popen(['open', '-a', 'Terminal', dir_path])
                else: # Linux
                    subprocess.Popen(['xdg-open', dir_path])
        except Exception:
            pass

    def _open_selected_files(self):
        """
        Obre els fitxers seleccionats amb l'aplicació per defecte del sistema.
        """
        files = self.selection_manager.get_selected()
        for f in files:
            try:
                if os.name == 'nt':  # Windows
                    os.startfile(f)
                elif os.name == 'posix':  # macOS i Linux
                    opener = 'open' if sys.platform == 'darwin' else 'xdg-open'
                    subprocess.call([opener, f])
            except Exception:
                pass

    def _selected_file_full_paths_to_clipboard(self):
        """
        Copia al cliboard del sistema les rutes completes dels fitxers seleccionats.
        Posa un \n per separar les rutes.
        """
        files = self.selection_manager.get_selected()
        if files:
            paths = "\n".join(files)
            self.master.clipboard_clear()
            self.master.clipboard_append(paths)
            self.master.update()  # now it stays on the clipboard after the window is closed
            messagebox.showinfo("Copia al porta-retalls", f"S'han copiat {len(files)} rutes completes al porta-retalls.")

    def _show_capitalize_prefix_dialog(self):
        from .capitalize_prefix_dialog import CapitalizePrefixDialog
        def on_ok(prefix):
            files = self.selection_manager.get_selected()
            count = 0
            if files and prefix:
                count = FileActions.capitalize_after_prefix(files, prefix)
            if count:
                messagebox.showinfo("Majúscula prefix", f"S'han reanomenat {count} fitxers.")
                self.file_grid.show_files(self.current_dir, keep_selection=True)
                self.selection_manager.clear()
                self._update_selection_count()
        CapitalizePrefixDialog(self.master, on_ok)

    def _rename_selected_files(self, transform, info_text):
        """
        Reanomena els fitxers seleccionats aplicant la funció transform al nom, utilitzant FileActions.
        """
        files = self.selection_manager.get_selected()
        count = FileActions.rename_custom(files, transform)
        if count:
            messagebox.showinfo(info_text, f"S'han reanomenat {count} fitxers.")
            self.file_grid.show_files(self.current_dir, keep_selection=True)
            self.selection_manager.clear()
            self._update_selection_count()

    def _lowercase_selected(self):
        files = self.selection_manager.get_selected()
        count = FileActions.rename_lower(files)
        if count:
            messagebox.showinfo("Minúscules", f"S'han reanomenat {count} fitxers.")
            self.file_grid.show_files(self.current_dir, keep_selection=True)
            self.selection_manager.clear()
            self._update_selection_count()

    def _uppercase_selected(self):
        files = self.selection_manager.get_selected()
        count = FileActions.rename_upper(files)
        if count:
            messagebox.showinfo("Majúscules", f"S'han reanomenat {count} fitxers.")
            self.file_grid.show_files(self.current_dir, keep_selection=True)
            self.selection_manager.clear()
            self._update_selection_count()

    def _setup_watcher(self):
        """
        Inicialitza el watcher de sistema de fitxers per detectar canvis.
        """
        self.watcher = FileSystemWatcher(self.current_dir, self._on_fs_change)
        self.watcher.start()

    def _on_dir_select(self, path):
        """
        Callback quan es selecciona un directori a l'arbre.
        """
        self.current_dir = path
        self.file_grid.show_files(path, keep_selection=True)
        self._update_selection_count()
        self.watcher.stop()
        self.watcher = FileSystemWatcher(self.current_dir, self._on_fs_change)
        self.watcher.start()

    def _on_file_select(self, selected_files):
        """
        Callback quan es seleccionen fitxers a la taula.
        """
        self.selection_manager.set_selected(selected_files)
        self._update_selection_count()

    def _update_selection_count(self):
        """
        Actualitza el recompte de fitxers seleccionats al panell inferior.
        """
        count = len(self.selection_manager.get_selected())
        self.selection_count_label.config(text=f"Fitxers seleccionats: {count}")

    def _select_start_dir(self):
        """
        Obre un diàleg per seleccionar el directori d'inici.
        """
        path = filedialog.askdirectory()
        if path:
            self.dir_tree.set_start_dir(path)
            self._on_dir_select(path)

    def _select_all(self):
        self.file_grid.select_all()
        self.selection_manager.set_selected(self.file_grid.get_selected_files())
        self._update_selection_count()

    def _add_all(self):
        self.file_grid.add_all()
        self.selection_manager.add_files(self.file_grid.get_selected_files())
        self._update_selection_count()

    def _deselect_all(self):
        self.file_grid.deselect_all()
        self.selection_manager.clear()
        self._update_selection_count()

    def _delete_selected(self):
        files = self.selection_manager.get_selected()
        if files:
            if messagebox.askyesno("Eliminar", f"Vols eliminar {len(files)} fitxers?"):
                FileActions.delete(files)
                self.file_grid.show_files(self.current_dir, keep_selection=True)
                self.selection_manager.clear()
                self._update_selection_count()

    def _copy_selected(self):
        files = self.selection_manager.get_selected()
        if files:
            dest = filedialog.askdirectory(title="Directori de destí")
            if dest:
                FileActions.copy(files, dest)

    def _move_selected(self):
        files = self.selection_manager.get_selected()
        if files:
            dest = filedialog.askdirectory(title="Directori de destí")
            if dest:
                FileActions.move(files, dest)
                self.file_grid.show_files(self.current_dir, keep_selection=True)
                self.selection_manager.clear()
                self._update_selection_count()

    def _search_replace(self):
        files = self.selection_manager.get_selected()
        if files:
            SearchReplaceDialog(self.master, files)

    def _on_fs_change(self):
        """
        Callback del watcher: actualitza arbre i taula si hi ha canvis.
        """
        self.dir_tree.set_start_dir(self.current_dir)
        self.file_grid.show_files(self.current_dir, keep_selection=True)
