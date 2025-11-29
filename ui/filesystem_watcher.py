"""
FileSystemWatcher
Detecta canvis al sistema de fitxers i notifica callbacks.
"""
import threading
import time
import os

class FileSystemWatcher:
    """
    Observa un directori i notifica canvis (fitxers/directoris afegits o eliminats).
    """
    def __init__(self, path, callback, interval=2):
        self.path = path
        self.callback = callback
        self.interval = interval
        self._running = False
        self._thread = None
        self._snapshot = set()

    def start(self):
        self._running = True
        self._snapshot = set(os.listdir(self.path))
        self._thread = threading.Thread(target=self._watch, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join()

    def _watch(self):
        while self._running:
            try:
                current = set(os.listdir(self.path))
                if current != self._snapshot:
                    self._snapshot = current
                    self.callback()
            except Exception:
                pass
            time.sleep(self.interval)
