"""
FileActions
Accions sobre la selecció de fitxers: eliminar, copiar, moure.
"""
import shutil
import os

class FileActions:
    """
    Proporciona accions sobre fitxers seleccionats: eliminar, copiar, moure.
    """

    @staticmethod
    def capitalize_after_prefix(files, prefix):
        """
        Reanomena els fitxers posant en majúscula la primera lletra del nom i totes les lletres que van després de TOTES les ocurrències del prefix.
        Retorna el nombre de fitxers modificats.
        """
        count = 0
        for f in files:
            dir_name = os.path.dirname(f)
            base_name = os.path.basename(f)
            # Majúscula la primera lletra
            new_name = base_name.capitalize()
            # Majúscula després de totes les ocurrències del prefix
            if prefix:
                i = 0
                while i < len(new_name):
                    idx = new_name.find(prefix, i)
                    if idx == -1:
                        break
                    after = idx + len(prefix)
                    if after < len(new_name):
                        new_name = new_name[:after] + new_name[after].upper() + new_name[after+1:]
                    i = after
            if new_name != base_name:
                new_path = os.path.join(dir_name, new_name)
                try:
                    os.rename(f, new_path)
                    count += 1
                except Exception:
                    pass
        return count

    @staticmethod
    def rename_upper(files):
        """
        Reanomena els fitxers posant el nom en majúscules.
        Retorna el nombre de fitxers modificats.
        """
        count = 0
        for f in files:
            dir_name = os.path.dirname(f)
            base_name = os.path.basename(f)
            new_name = base_name.upper()
            if new_name != base_name:
                new_path = os.path.join(dir_name, new_name)
                try:
                    os.rename(f, new_path)
                    count += 1
                except Exception:
                    pass
        return count

    @staticmethod
    def rename_lower(files):
        """
        Reanomena els fitxers posant el nom en minúscules.
        Retorna el nombre de fitxers modificats.
        """
        count = 0
        for f in files:
            dir_name = os.path.dirname(f)
            base_name = os.path.basename(f)
            new_name = base_name.lower()
            if new_name != base_name:
                new_path = os.path.join(dir_name, new_name)
                try:
                    os.rename(f, new_path)
                    count += 1
                except Exception:
                    pass
        return count

    @staticmethod
    def rename_custom(files, transform):
        """
        Reanomena els fitxers aplicant la funció transform al nom.
        Retorna el nombre de fitxers modificats.
        """
        count = 0
        for f in files:
            dir_name = os.path.dirname(f)
            base_name = os.path.basename(f)
            new_name = transform(base_name)
            if new_name != base_name:
                new_path = os.path.join(dir_name, new_name)
                try:
                    os.rename(f, new_path)
                    count += 1
                except Exception:
                    pass
        return count

    @staticmethod
    def delete(files):
        for f in files:
            try:
                os.remove(f)
            except Exception:
                pass

    @staticmethod
    def copy(files, dest_dir):
        for f in files:
            try:
                shutil.copy2(f, dest_dir)
            except Exception:
                pass

    @staticmethod
    def move(files, dest_dir):
        for f in files:
            try:
                shutil.move(f, dest_dir)
            except Exception:
                pass
