import pygame
from inventory import Inventory

class Character:
    def __init__(self, x, y, width, height, image_path, Inventories: list[Inventory] = None, attribut=dict):

        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.image.load(image_path)  # Chargement de l'image
        

       

    def draw(self, screen):
        """ Dessine le personnage à l'écran """
        screen.blit(self.image, self.rect)  # Afficher l'image du personnage

    def get_position(self):
        """ Renvoie la position actuelle du personnage """
        return self.rect.x, self.rect.y

    def is_colliding_with(self, other_rect):
        """ Vérifie si le personnage entre en collision avec un autre objet """
        return self.rect.colliderect(other_rect)
