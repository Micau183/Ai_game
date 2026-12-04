from imageGenerator import ImageGenerator
from codeGenerator import CodeGenerator
from deep_translator import GoogleTranslator

# from textGenerator import TextGenerator

import ollama
import re


class AIManager:
    def __init__(self, prompt):
        # self.textGenerator = TextGenerator()

        self.prompt = GoogleTranslator(source='auto', target='en').translate(prompt) 
        self.dico = {}

    def completion_balisee(self, modele="aiManager"):
        """Envoie un prompt à l'IA et retourne la réponse."""
        reponse = ollama.chat(
            model=modele,
            messages=[{"role": "user", "content": self.prompt}]
        )
        print(reponse["message"]["content"])
        return reponse["message"]["content"]




    def extraire_valeurs(self, texte):
        """Extrait les informations d'un texte formaté et les renvoie dans un dictionnaire."""
        
        # Fonction pour nettoyer et valider les valeurs extraites
        def clean_value(val):
            # Retourne None si la valeur est "None" (en minuscules), sinon la valeur sans espaces superflus
            return None if val.lower() == "none" else val.strip()

        # Dictionnaire d'informations à extraire
        informations = {
            "Character_Name_1": None,
            "Character_Description_1": None,
            "Character_Class_1" : None,
        }

        # Boucle à travers chaque clé pour chercher dans le texte correspondant
        for key in informations:
            # Utilisation d'une regex améliorée pour capter la valeur après le ":" et avant la prochaine virgule ou la fin du texte
            match = re.search(rf"{key}\s*:\s*(.*?)(?=\s*,|\s*$)", texte)
            
            if match:
                # Si une correspondance est trouvée, on nettoie la valeur
                informations[key] = clean_value(match.group(1))

                # Pour les noms des personnages, on remplace les espaces par des underscores, si la valeur n'est pas None
                if key == "Character_Name_1" and informations["Character_Name_1"]:
                    informations["Character_Name_1"] = informations["Character_Name_1"].replace(" ", "_").lower()
                if key == "Character_Name_2" and informations["Character_Name_2"]:
                    informations["Character_Name_2"] = informations["Character_Name_2"].replace(" ", "_").lower()

        # Stockage des informations dans un attribut d'instance (si nécessaire)
        self.dico = informations
        
        # Retourner les informations extraites
        return informations


    
    def traiter_valeurs(self):

        if self.dico.get("Character_Class_1") is not None:
            print("generation_class1")
            #à refaire propre
            codeGenerator1 = CodeGenerator(nom_class=self.dico.get("Character_Class_1"), nom=self.dico.get("Character_Name_1"), path="V1/characters/orange_cat.png", description=self.dico.get("Character_Description_1"))
            codeGenerator1.create_class()
            codeGenerator1.create_instances()
            print("class générée")  
            
        
        if self.dico.get("Character_Name_1") is not None:

            # print("generation_image1")
            # imageGenerator1 = ImageGenerator(self.dico.get("Nom_Personnage_1"), self.dico.get("Description_Personnage_1"))
            # imageGenerator1.generate_image()
            # print("image générée")
            
            print("generation_code1")
            codeGenerator1 = CodeGenerator(nom_class=self.dico.get("Character_Class_1"), nom=self.dico.get("Character_Name_1"), path="V1/characters/orange_cat.png")
            codeGenerator1.create_character()
            print("code généré")

        if self.dico.get("Character_Name_2") is not None:
        #     print("generation_image2")
        #     imageGenerator2 = ImageGenerator(self.dico.get("Nom_Personnage_2"), self.dico.get("Description_Personnage_2"))
        #     imageGenerator2.generate_image()
        #     print("image générée")
            
            print("generation_code2")
            codeGenerator2 = CodeGenerator(self.dico.get("Character_Name_2"), "V1/characters/orange_cat.png")
            codeGenerator2.create_character()
            print("code généré")





        
        
           

def main():
    ai_manager = AIManager("create a frog named froggy")
    # Récupération de la réponse de l'IA
    resultat = ai_manager.completion_balisee()
    
    # Extraction des valeurs
    valeurs = ai_manager.extraire_valeurs(resultat)

    print("Résultats :")
    for key, value in valeurs.items():
        print(f"{key} : {value}")

    ai_manager.traiter_valeurs()

    


if __name__ == "__main__":
    main()
