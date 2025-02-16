import pygame
from screen import Screen

class Background:
    def __init__(self, screen: Screen):
        self.screen = screen
        self.image = pygame.image.load("V1/background/sunset.jpg")  # Charge l'image de fond
        self.rect = self.image.get_rect()  # Récupère le rectangle pour l'affichage

    def switch_background(self, background_path: str):
        """Change l'image de fond."""
        self.image = pygame.image.load(background_path)
        self.rect = self.image.get_rect()

    def update(self):
        """Affiche l'image de fond sur l'écran."""
        self.screen.get_display().blit(self.image, (0, 0))
