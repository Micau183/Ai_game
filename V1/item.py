import pygame

class Item:
    def __init__(self, x, y, width, height, image_path, name="Item", description="No description", value=1):
        # Initialisation de l'élément avec ses propriétés de base
        self.rect = pygame.Rect(x, y, width, height)  # Position et dimensions
        self.image = pygame.image.load(image_path)  # Chargement de l'image à partir du chemin spécifié
        self.name = name  # Nom de l'objet
        self.description = description  # Description de l'objet
        self.value = value  # Valeur de l'objet, peut être utilisé pour des objets d'inventaire
        self.is_collected = False  # Statut indiquant si l'objet a été collecté

#     def draw(self, screen):
#         """ Dessine l'item à l'écran """
#         if not self.is_collected:  # Seulement dessiner si l'objet n'a pas été collecté
#             screen.blit(self.image, self.rect.topleft)

#     def collect(self):
#         """ Marque l'objet comme collecté """
#         self.is_collected = True

#     def get_position(self):
#         """ Retourne la position actuelle de l'objet """
#         return self.rect.x, self.rect.y

#     def interact(self):
#         """ Permet d'interagir avec l'objet (ex. l'ajouter à l'inventaire) """
#         print(f"{self.name} a été collecté ! {self.description}")

#     def reset(self, x, y):
#         """ Réinitialise l'objet à sa position initiale """
#         self.rect.x = x
#         self.rect.y = y
#         self.is_collected = False

# # Exemple d'utilisation
# pygame.init()
# screen = pygame.display.set_mode((800, 600))
# pygame.display.set_caption("Item Example")

# # Créer un item avec une image et des propriétés
# item = Item(200, 200, 50, 50, "item_image.png", name="Potion", description="Une potion de soin", value=10)

# running = True
# while running:
#     screen.fill((255, 255, 255))  # Fond blanc

   
