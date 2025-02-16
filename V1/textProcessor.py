
import ollama


class TextProcessor:
    def __init__(self):
        self.result = None  # Stocke le résultat du traitement
        self.ui_text = """import pygame
from text_input import TextInput

class Button:
    def __init__(self, x, y, width, height, text, font, text_color, button_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.text_color = text_color
        self.button_color = button_color

    def draw(self, screen):
        
        pygame.draw.rect(screen, self.button_color, self.rect)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        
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
        
        start_button = Button(1100, 200, 150, 60, "Start", self.font, (255, 255, 255), (0, 128, 0))
        quit_button = Button(1100, 300, 150, 60, "Quit", self.font, (255, 255, 255), (128, 0, 0))
        self.buttons.append(start_button)
        self.buttons.append(quit_button)

    def draw(self):
        
        for button in self.buttons:
            button.draw(self.screen)

        # Dessiner le champ de texte avec une bordure noire
        self.text_input.draw(self.screen)

    def handle_events(self, event):
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in self.buttons:
                if button.is_clicked(event.pos):
                    if button.text == "Start":
                        print("Start button clicked!")  # Démarrer le jeu
                    elif button.text == "Quit":
                        pygame.quit()  # Quitter le jeu

        # Passer les événements au champ de texte
        self.text_input.handle_event(event)
"""

    def modif_code(self,code):
        return code.replace("```python", "").replace("```", "").strip()
    
    def modifier_fichier_python(self, chemin_du_fichier, nouveau_texte):
        with open(chemin_du_fichier, 'w', encoding='utf-8') as fichier:
            fichier.write(nouveau_texte)
    

    def process_text(self, text):
        """Traite le texte reçu (ex: faire des calculs)"""

        client = ollama.Client()
        # Define the model and the input prompt
        model = "codewriter"
        response = client.generate(model=model, prompt= self.ui_text + text)

        print("Response from Ollama:")
        print(response.response)

        striped = self.modif_code(response.response)

                # Modifier le fichier
        self.modifier_fichier_python("V1/ui.py", striped)
        
        # Recharger le module pour prendre en compte les changements
        
        


        try:
            self.result = print("Le texte tapé est : " + text) # Exemple : Évaluer une expression mathématique
        except Exception as e:
            self.result = f"Erreur: {e}"
        
        return self.result
