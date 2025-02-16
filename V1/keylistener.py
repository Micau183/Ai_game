import pygame
class KeyListener:
    def __init__(self):
        self.keys: list[int] = []
        pygame.key.set_repeat(400, 50)  # Délai avant répétition (400 ms), puis répétition toutes les 50 ms.

    def add_key(self, key):
        if key not in self.keys:
            self.keys.append(key)

    def remove_key(self, key):
        if key in self.keys:
            self.keys.remove(key)

    def key_pressed(self, key):
        return key in self.keys

    def clear(self):
        self.keys.clear()