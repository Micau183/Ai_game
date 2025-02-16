import pygame
import importlib
import os
from screen import Screen
from background import Background
import ui  # Import the ui module

class Game:
    def __init__(self):
        self.running = True
        self.screen = Screen()
        self.background = Background(self.screen)
        self.ui = ui.UI(self.screen.get_display())  # Create an instance of the UI class from the ui module
        self.text_input = ""  # Initialize the text_input attribute
        self.is_new = False
        self.last_modified_time = self.get_last_modified_time()

    def get_last_modified_time(self):
        """Obtain the last modified time of the ui.py file."""
        try:
            return os.path.getmtime('V1/ui.py')
        except FileNotFoundError:
            return 0  # Return 0 if the file doesn't exist

    def check_for_file_update(self):
        """Check if the file has been updated."""
        current_modified_time = self.get_last_modified_time()
        if current_modified_time != self.last_modified_time:
            self.last_modified_time = current_modified_time
            return True
        return False

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                # Handle UI events and get any text input
                new_text = self.ui.handle_events(event)
                if new_text:
                    self.text_input = new_text  # Store the new text in self.text_input

            # Reload the ui module if needed
            if self.check_for_file_update():
                print("reloading UI due to file change...")
                importlib.reload(ui)
                self.ui = ui.UI(self.screen.get_display())  # Recreate the UI instance after reload
                self.is_new = False

            self.background.update()
            self.ui.draw()  # Draw UI elements
            self.screen.update()
