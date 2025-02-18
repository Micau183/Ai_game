import pygame
from text_input import TextInput
from button import Button
from character import Character
from imageProcessor import ImageProcessor

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 48)
        self.buttons = []
        self.characters = []

        # Champ de texte bien centré
        self.text_input = TextInput(
            10, 650, 900, 60,
            text_color=(0, 0, 0),
            bg_color=(200, 200, 200),
            border_color=(255, 0, 0)
        )
        self.create_buttons()
        self.create_characters()

    def create_buttons(self):
        start_button = Button(1100, 200, 150, 60, "Start", self.font, (255, 255, 255), (0, 128, 0))
        quit_button = Button(1100, 300, 150, 60, "Quit", self.font, (255, 255, 255), (128, 0, 0))
        self.buttons.append(start_button)
        self.buttons.append(quit_button)

    def create_texture(self, name, prompt, width=64, height=64):
        newTexture = ImageProcessor(name, prompt, width, height)
        newTexture.generate_image()

    def create_characters(self):

        #if the texture does not exist : 
        self.create_texture("orange_cat", "an orange cat with white stripes")
        cat = Character(50, 300, 64, 64, "V1/characters/orange_cat.png")
        self.characters.append(cat)

        # Create a blue tiger next to the orange cat
        self.create_texture("blue_tiger", "a blue tiger with black spots", width=64, height=64)
        tiger = Character(220, 300, 64, 64, "V1/characters/blue_tiger.png")
        self.characters.append(tiger)

    def draw(self):
        for button in self.buttons:
            button.draw(self.screen)
        
        for character in self.characters:
            character.draw(self.screen)

        # Dessiner le champ de texte avec une bordure noire
        self.text_input.draw(self.screen)

    def handle_events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in self.buttons:
                if button.is_clicked(event.pos):
                    if button.text == "Start":
                        print("Start button clicked!")
                    elif button.text == "Quit":
                        pygame.quit()

        # Passer les événements au champ de texte
        self.text_input.handle_event(event)