import pygame
from inventory import Inventory
from position import Position

class Character:
    def __init__(self, position, image_path, Inventories: list[Inventory] = None, attribut=dict):
       
        
        self.rect = pygame.Rect(position.x, position.y, position.width, position.height)
        self.image = pygame.image.load(image_path)  # Chargement de l'image
        

    def draw(self, screen):
        """ Dessine le personnage à l'écran """
        screen.blit(self.image, self.rect)  # Afficher l'image du personnage

    def get_position(self):
        """ Renvoie la position actuelle du personnage """
        return self.rect.x, self.rect.y


