from imageGenerator import ImageGenerator
from codeGenerator import CodeGenerator
# from textGenerator import TextGenerator

import ollama
import re


class AIManager:
    def __init__(self, prompt):
        # self.textGenerator = TextGenerator()

        self.prompt = prompt 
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
        """Extrait les informations"""
        def clean_value(val):
            return None if val.lower() == "none" else val.strip()

        informations = {
            "Nom_Personnage_1": None,
            "Description_Personnage_1": None,
            "Nom_Personnage_2": None,
            "Description_Personnage_2": None
        }

        for key in informations:
            # Utilisation d'une regex améliorée pour matcher le texte et éviter des problèmes de mise en forme
            match = re.search(rf"{key}\s*:\s*(.*?)(?=\s*,|\s*$)", texte)  # Ajout de la gestion des retours à la ligne et de la fin de chaîne
            if match:
                informations[key] = clean_value(match.group(1))

        self.dico = informations
        return informations

    
    def traiter_valeurs(self):
        if self.dico.get("Nom_Personnage_1") is not None:

            # print("generation_image1")
            # imageGenerator1 = ImageGenerator(self.dico.get("Nom_Personnage_1"), self.dico.get("Description_Personnage_1"))
            # imageGenerator1.generate_image()
            # print("image générée")
            
            print("generation_code1")
            codeGenerator1 = CodeGenerator(self.dico.get("Nom_Personnage_1"), "V1/characters/orange_cat.png")
            codeGenerator1.create_character()
            print("code généré")

        # if self.dico.get("Nom_Personnage_2") is not None:
        #     print("generation_image2")
        #     imageGenerator2 = ImageGenerator(self.dico.get("Nom_Personnage_2"), self.dico.get("Description_Personnage_2"))
        #     imageGenerator2.generate_image()
        #     print("image générée")

        
        
           

def main():
    ai_manager = AIManager("Un montagnard avec des cheveux gris")
    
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
