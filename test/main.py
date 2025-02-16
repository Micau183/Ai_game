import pygame
import random
import sys

# Initialisation de pygame
pygame.init()

# Paramètres de la fenêtre
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Jeu Simple OOP")

# Couleurs
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Vitesse du jeu
clock = pygame.time.Clock()
game_speed = 5

# Classe Joueur
class Player:
    def __init__(self, x, y, width, height, velocity):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity = velocity

    def draw(self):
        pygame.draw.rect(screen, WHITE, (self.x, self.y, self.width, self.height))

    def move(self, keys):
        if keys[pygame.K_q] and self.x > 0:  # Déplacement à gauche avec Q
            self.x -= self.velocity
        if keys[pygame.K_d] and self.x < screen_width - self.width:  # Déplacement à droite avec D
            self.x += self.velocity
        if keys[pygame.K_z] and self.y > 0:  # Déplacement vers le haut avec Z
            self.y -= self.velocity
        if keys[pygame.K_s] and self.y < screen_height - self.height:  # Déplacement vers le bas avec S
            self.y += self.velocity

# Classe Obstacle
class Obstacle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def draw(self):
        pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))

    def move(self):
        self.y += game_speed

# Classe Jeu
class Game:
    def __init__(self):
        self.player = Player(screen_width // 2 - 25, screen_height - 60, 50, 50, 10)
        self.obstacles = []
        self.running = True

    def generate_obstacle(self):
        x = random.randint(0, screen_width - 50)
        y = -50
        self.obstacles.append(Obstacle(x, y, 50, 50))

    def check_collision(self):
        player_rect = pygame.Rect(self.player.x, self.player.y, self.player.width, self.player.height)
        for obstacle in self.obstacles:
            obstacle_rect = pygame.Rect(obstacle.x, obstacle.y, obstacle.width, obstacle.height)
            if player_rect.colliderect(obstacle_rect):
                return True
        return False

    def update(self):
        # Gestion des événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Déplacer le joueur
        keys = pygame.key.get_pressed()
        self.player.move(keys)

        # Déplacer les obstacles
        for obstacle in self.obstacles:
            obstacle.move()

        # Générer de nouveaux obstacles
        if random.random() < 0.02:
            self.generate_obstacle()

        # Vérifier les collisions
        if self.check_collision():
            print("Game Over!")
            self.running = False

    def draw(self):
        screen.fill(BLACK)
        self.player.draw()
        for obstacle in self.obstacles:
            obstacle.draw()
        pygame.display.flip()

# Fonction principale
def game_loop():
    game = Game()

    while game.running:
        game.update()
        game.draw()
        clock.tick(60)

# Lancer le jeu
game_loop()
