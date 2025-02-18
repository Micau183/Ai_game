import pygame
from text_input import TextInput
from button import Button
from character import Character
from imageProcessor import ImageProcessor
from position import Position

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 48)
        self.buttons = []
        self.characters = []

        self.character_position = [
            Position(30, 250, 220, 300),
            Position(270, 250, 220, 300),
            Position(530, 50, 220, 300),
            Position(780, 50, 220, 300)
        ]
        self.item_position = []
        self.taken = []

        # Champ de texte bien centré
        self.text_input = TextInput(
            10, 650, 900, 60,
            text_color=(0, 0, 0),
            bg_color=(200, 200, 200),
            border_color=(255, 0, 0)
        )
        self.create_buttons()
        self.create_characters()

    def get_position_character(self):
        """Renvoie une position disponible et l'ajoute dans taken."""
        if self.character_position:
            pos = self.character_position.pop(0)  # Prend la première position disponible
            self.taken.append(pos)  # Marque cette position comme prise
            return pos
        return Position(0,0,0,0) 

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
        #self.create_texture("orange_cat", "an orange cat with white stripes")
        pos_cat = self.get_position_character()
        cat = Character(pos_cat, "V1/characters/orange_cat.png")
        self.characters.append(cat)

        pos_dog = self.get_position_character()
        dog = Character(pos_dog, "V1/characters/happydogo_wbg.png")
        self.characters.append(dog)

        pos_pap = self.get_position_character()
        pap = Character(pos_pap, "V1/characters/red_butterfly.png")
        self.characters.append(pap)

        pos_dog = self.get_position_character()
        dog = Character(pos_dog, "V1/characters/happydogo_wbg.png")
        self.characters.append(dog)
       
      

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