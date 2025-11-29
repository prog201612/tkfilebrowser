"""
SelectionManager
Gestiona la selecció múltiple de fitxers i la persistència entre directoris.
"""
class SelectionManager:
    """
    Gestiona la selecció múltiple de fitxers i la persistència entre canvis de directori.
    """
    def __init__(self):
        self.selected_files = set()

    def add_files(self, files):
        self.selected_files.update(files)

    def remove_files(self, files):
        self.selected_files.difference_update(files)

    def clear(self):
        self.selected_files.clear()

    def get_selected(self):
        return list(self.selected_files)

    def set_selected(self, files):
        self.selected_files = set(files)
