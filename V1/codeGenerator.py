import json
import ollama

class CodeGenerator:
    def __init__(self, nom="", description="", nom_class="", path=""):
        
        self.nom = nom
        self.description = description
        self.nom_class = nom_class
        self.path = path
        

        self.result = None  # Stocke le résultat du traitement
        

    def modif_code(self, code):
        return (code.replace("```python", "")
                    .replace("```", "")
                    .replace("é", "e")
                    .strip())

    
    

    def process_code(self, text, model="codewriter"):
        """Traite le texte reçu (ex: faire des calculs)"""

        client = ollama.Client()
        
        response = client.generate(model=model, prompt=text)

        print("Response from Ollama:")
        print(response.response)

        self.result = self.modif_code(response.response)
        

    def modifier_fichier_python(self, critere, remplacement, file_to_modify):
        """
        Modifie les lignes dans un fichier Python en fonction d'un critère donné.

        :param nom_fichier: Le chemin du fichier Python à modifier.
        :param critere: Une fonction qui retourne True pour les lignes à modifier.
        :param remplacement: Une fonction qui génère la nouvelle ligne.
        """
        with open(file_to_modify, 'r') as fichier:
            lignes = fichier.readlines()

        nouvelles_lignes = []
        for ligne in lignes:
            if critere(ligne):  # Vérifie si la ligne correspond au critère
                nouvelles_lignes.append(remplacement(ligne))  # Modifie la ligne
            else:
                nouvelles_lignes.append(ligne)  # Conserve la ligne telle quelle

        with open(file_to_modify, 'w') as fichier:
            fichier.writelines(nouvelles_lignes)

    def create_character(self):

        def critere(ligne):
            return "#create_more_character" in ligne
        
        def remplacement(ligne):
            return (
                f"        {self.nom} = {self.nom_class}('{self.nom}', '{self.path}')\n"
                f"        self.created_characters[{self.nom}.name] = {self.nom}\n"
                "\n"
                "        #create_more_character \n"
            )

        #create_more_character"
        
        self.modifier_fichier_python(critere, remplacement, file_to_modify="V1/ui.py")

    def create_class(self):
        def critere(ligne):
            return "#create_more_class" in ligne
        
        with open("game_data.txt", "r") as file:
            game_data_text = file.read()
        
        with open("example_pokemon.txt", "r") as file:
            example_text = file.read()

        end_prompt = (
            f"Create a new class {self.nom_class} that inherits from the Character class.\n"
            f"Define specific attributes and methods for the {self.nom_class} class, making sure it has unique behaviors.\n"
            f"Additionally, you may create sub-classes inheriting from the Inventory or Element classes, depending on the design.\n"
            f"Please ensure that the {self.nom_class} class itself is not instantiated in this file.\n"
            f"Do not write any code outside of the class definition.\n"
            f"Here is an example of a Pokemon class that inherits from the Character class:\n"
        )

        # Construire le prompt complet
        full_prompt = game_data_text + "\n" + end_prompt + "\n" + example_text

        print(full_prompt)  

        self.process_code(full_prompt)
        
        def remplacement(ligne):
                
                return (
                f"{self.result}"
                f"\n"
                f"#create_more_class \n"
                )
            

        self.modifier_fichier_python(critere, remplacement, file_to_modify="V1/generated_class.py")


    def create_instances(self):
        def critere(ligne):
            return "#create_more_instances" in ligne
        
        with open("V1/generated_class.py", "r") as file:
            generated = file.read()
        

        end_prompt = (
            f"Create the {self.nom_class} {self.nom}, with the description : {self.description} and the path : {self.path} \n"
            f"You can use the code given above and only this code. \n"
            f"Do not create any class or function, only the instances. \n"
            f"Once you created {self.nom}, add it to the created_character by following the example : \n"
            f""" cat = Character("cat", "V1/characters/orange_cat.png")
                self.created_characters[cat.name] = cat"""
        )

        # Construire le prompt complet
        full_prompt = generated + "\n" + end_prompt

        print(full_prompt)  

        self.process_code(full_prompt)
        
        def remplacement(ligne):
                
                return (
                f"        {self.result}"
                f"\n"
                f"        #create_more_instances \n"
                )
            

        self.modifier_fichier_python(critere, remplacement, file_to_modify="V1/ui.py")

    