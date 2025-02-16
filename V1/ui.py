import pygame
from text_input import TextInput

class Button:
    def __init__(self, x, y, width, height, text, font, text_color, button_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.text_color = text_color
        self.button_color = button_color

    def draw(self, screen):
        """ Dessine le bouton """
        pygame.draw.rect(screen, self.button_color, self.rect)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        """ Vérifie si le bouton a été cliqué """
        return self.rect.collidepoint(pos)

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 48)  # Police pour le texte
        self.buttons = []
        
        # Champ de texte bien centré
        self.text_input = TextInput(
            10, 650, 900, 60,  # (x, y, largeur, hauteur)
            text_color=(0, 0, 0), 
            bg_color=(200, 200, 200),
            border_color=(255, 0, 0)  # Bordure noire
        )
        self.create_buttons()

    def create_buttons(self):
        """ Crée des boutons sur le côté droit de l'écran """
        start_button = Button(1100, 200, 150, 60, "Start", self.font, (255, 255, 255), (0, 128, 0))
        quit_button = Button(1100, 300, 150, 60, "Quit", self.font, (255, 255, 255), (128, 0, 0))
        self.buttons.append(start_button)
        self.buttons.append(quit_button)

    def draw(self):
        """ Dessine tous les éléments de l'interface utilisateur """
        for button in self.buttons:
            button.draw(self.screen)

        # Dessiner le champ de texte avec une bordure noire
        self.text_input.draw(self.screen)

    def handle_events(self, event):
        """ Gère les événements liés à l'interface utilisateur et au champ de texte """
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in self.buttons:
                if button.is_clicked(event.pos):
                    if button.text == "Start":
                        print("Start button clicked!")  # Démarrer le jeu
                    elif button.text == "Quit":
                        pygame.quit()  # Quitter le jeu

        # Passer les événements au champ de texte
        self.text_input.handle_event(event)
