# from imageGenerator import ImageGenerator
# from codeGenerator import CodeGenerator
# from textGenerator import TextGenerator

import ollama
import re


class AIManager:
    def __init__(self, prompt):
        # self.imageGenerator = ImageGenerator()
        # self.codeGenerator = CodeGenerator()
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
        """Extrait les informations des personnages et leurs textures."""
        def clean_value(val):
            return None if val.lower() == "None" else val.strip()

        personnages = {
            "Nom_Personnage_1": None,
            "Nom_Personnage_2": None,
            "Nom_Personnage_3": None,
            "Nom_Personnage_4": None
        }

        for key in personnages:
            match = re.search(fr"{key}\s*:\s*(.+)", texte)
            if match:
                personnages[key] = clean_value(match.group(1))

        self.dico = personnages
        return personnages  
    
    def traiter_valeurs(self):

        if self.dico.get("Nom_Personnage_1") is not None:
            print(f"Personnage 1 : {self.dico['Nom_Personnage_1']}")
        if self.dico.get("Nom_Personnage_2") is not None:        
            print(f"Personnage 2 : {self.dico['Nom_Personnage_2']}") 
        if self.dico.get("Nom_Personnage_3") is not None:
            print(f"Personnage 3 : {self.dico['Nom_Personnage_3']}")
        if self.dico.get("Nom_Personnage_4") is not None:
            print(f"Personnage 4 : {self.dico['Nom_Personnage_4']}")
           

def main():
    ai_manager = AIManager("Je me promene dans la foret et je rencontre un magicien et son chien")
    
    # Récupération de la réponse de l'IA
    resultat = ai_manager.completion_balisee()
    
    # Extraction des valeurs
    valeurs = ai_manager.extraire_valeurs(resultat)

    print("Résultats :")
    for key, value in valeurs.items():
        print(f"{key} : {value}")


if __name__ == "__main__":
    main()
