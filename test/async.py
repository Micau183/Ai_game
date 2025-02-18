import pygame
import threading
import time

# Initialisation de Pygame
pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

# Charger la texture temporaire
texture_temporaire = pygame.Surface((50, 50))
texture_temporaire.fill((200, 0, 0))  # Rouge par défaut

# Variable pour stocker la vraie texture une fois prête
texture_personnage = texture_temporaire
calcul_en_cours = False

def generer_texture():
    """Simule un calcul long pour générer une texture."""
    global texture_personnage, calcul_en_cours

    calcul_en_cours = True  # Drapeau : Calcul en cours
    print("Génération de la texture...")
    
    time.sleep(3)  # Simule un long calcul
    
    # Créer la vraie texture
    nouvelle_texture = pygame.Surface((50, 50))
    nouvelle_texture.fill((0, 200, 0))  # Vert, une fois chargé

    texture_personnage = nouvelle_texture  # Met à jour la texture
    calcul_en_cours = False
    print("Texture générée !")

running = True
while running:
    screen.fill((0, 0, 0))  # Fond noir

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if not calcul_en_cours:  # Lancer le calcul si pas déjà en cours
                threading.Thread(target=generer_texture, daemon=True).start()

    # Dessiner la texture actuelle du personnage (qui change une fois le calcul terminé)
    screen.blit(texture_personnage, (175, 125))

    pygame.display.flip()
    clock.tick(60)  # Maintient la fluidité

pygame.quit()
