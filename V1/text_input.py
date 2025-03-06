import pygame
from textProcessor import TextProcessor
# from aiManager import AiManager 

class TextInput:
    def __init__(self, x, y, width, height, font_size=36, text_color=(0, 0, 0), bg_color=(200, 200, 200), border_color=(0, 0, 0)):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.Font(None, font_size)
        self.text_color = text_color
        self.bg_color = bg_color
        self.border_color = border_color
        self.text = ""  # Texte en cours de saisie
        self.validated_texts = []  # Liste des textes validés
        self.max_lines = 3  # Nombre maximum de lignes affichées
        self.active = False  # Indique si l'utilisateur peut écrire
        self.scroll_offset = 0  # Décalage du texte pour scroller
        self.border_size = 3
        self.processor = TextProcessor()
        # self.aiManager = AiManager()

    def handle_event(self, event):
        """ Gère les événements clavier et souris """
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)  # Active si cliqué

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]  # Supprimer un caractère
            elif event.key == pygame.K_RETURN:
                if self.text.strip():  # Ajouter le texte validé si non vide
                    self.validated_texts.append(self.text)
                    self.processor.process_text(self.text)  # à delete


                    self.aiManager.process(self.text) # call de l'ia
                    
                    if len(self.validated_texts) > self.max_lines:
                        self.validated_texts.pop(0)  # Supprimer le plus ancien si dépassement
                self.text = ""  # Réinitialiser la saisie après validation
                self.scroll_offset = 0  # Réinitialiser l'offset du texte
            else:
                self.text += event.unicode  # Ajouter le caractère tapé

    def get_last_validated_text(self):
        """ Retourne le dernier texte validé """
        if self.validated_texts:
            return self.validated_texts[-1]  # Dernier texte validé
        return None

    def draw(self, screen):
        """ Dessine le champ de texte et le texte validé au-dessus """
        pygame.draw.rect(screen, self.bg_color, self.rect)  # Fond du champ
        pygame.draw.rect(screen, self.border_color, self.rect, self.border_size if self.active else 1)  # Bordure

        # Dessiner le texte en cours de saisie avec défilement horizontal
        text_surface = self.font.render(self.text, True, self.text_color)
        screen.blit(text_surface, (self.rect.x + self.border_size + 5 - self.scroll_offset, self.rect.y + 10))

        # Afficher les textes validés
        y_offset = self.rect.y - (len(self.validated_texts) * (self.font.get_height() + 5))
        for line in self.validated_texts:
            line_surface = self.font.render(line, True, (255, 255, 255))
            screen.blit(line_surface, (self.rect.x + self.border_size, y_offset))
            y_offset += (self.font.get_height() + 10)  # Espacement entre les entrées

        # Si le texte dépasse, activer un défilement horizontal
        if text_surface.get_width() > self.rect.width - 10:
            self.scroll_offset = text_surface.get_width() - self.rect.width + 10
        else:
            self.scroll_offset = 0
