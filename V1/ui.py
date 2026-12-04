import pygame
from text_input import TextInput
from button import Button
from character import Character
from imageProcessor import ImageProcessor
from position import Position
from generated_class import *

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 48)
        self.buttons = []
        self.characters = {}  # Dictionnaire des personnages "en jeu"
        self.created_characters = {}  # Dictionnaire des personnages créés mais pas encore "en jeu"
        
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
        # Crée les personnages mais ne les ajoute pas encore au jeu
        cat = Character("cat", "V1/characters/orange_cat.png")
        self.created_characters[cat.name] = cat

        alice = Character('alice', 'V1/characters/orange_cat.png')
        self.created_characters[alice.name] = alice

        bob = Character('bob', 'V1/characters/orange_cat.png')
        self.created_characters[bob.name] = bob
    

        froggy = Amphibian('froggy', 'V1/characters/orange_cat.png')
        self.created_characters[froggy.name] = froggy

        #create_more_character 
 
  
        froggy = Amphibian("Froggy", "V1/characters/frog.png", "pond")
        created_character = {}
        created_character["froggy"] = froggy
        print(froggy.habitat)  # pond
        froggy.eat("insects")  
        froggy.eat("leaves") 
        froggy.adapt_to_environment()
        #create_more_instances 
        
               
    def add_character_to_game(self):

        cat = self.created_characters.get("cat")
        pos_cat = self.get_position_character()
        cat.set_position(pos_cat)
        self.characters[cat.name] = cat



    def draw(self):
        for button in self.buttons:
            button.draw(self.screen)
        
        for character in self.characters.values():
            character.draw(self.screen)

        # Dessiner le champ de texte avec une bordure noire
        self.text_input.draw(self.screen)

    def handle_events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in self.buttons:
                if button.is_clicked(event.pos):
                    if button.text == "Start":
                        print("Start button clicked!")
                        self.add_character_to_game()
                    elif button.text == "Quit":
                        pygame.quit()

        # Passer les événements au champ de texte
        self.text_input.handle_event(event)
