import pygame
from screen import Screen
from background import Background

from ui import UI

class Game:
    def __init__(self):
        self.running = True
        self.screen = Screen()
        self.background = Background(self.screen)
        self.ui = UI(self.screen.get_display())

    def run(self):
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    self.ui.handle_events(event)  # Gère les événements UI

                self.background.update()
                self.ui.draw()  # Affiche l'interface utilisateur
                self.screen.update()
