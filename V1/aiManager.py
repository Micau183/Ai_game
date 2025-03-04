from imageGenerator import ImageGenerator
from codeGenerator import CodeGenerator 
from textGenerator import TextGenerator

class AIManager:

    def __init__(self):
        self.imageGenerator = ImageGenerator()
        self.codeGenerator = CodeGenerator()
        self.textGenerator = TextGenerator()
        

    def process(self, input_text):
        pass
