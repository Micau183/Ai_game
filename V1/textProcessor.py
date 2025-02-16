
import ollama


class TextProcessor:
    def __init__(self):
        self.result = None  # Stocke le résultat du traitement
        with open("V1/ui.py", "r", encoding="utf-8") as f:
            self.ui_text = f.read()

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
