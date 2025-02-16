import pygame
from item import Item

class Inventory:

    def __init__(self, x, y, width, height, image_path, Object: list[Item] = None):
       
        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.image.load(image_path)  # Chargement de l'image
        self.image = pygame.transform.scale(self.image, (width, height))  # Redimensionner l'image