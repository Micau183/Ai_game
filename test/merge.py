import autocoded
import importlib
import ollama


def modifier_fichier_python(chemin_du_fichier, nouveau_texte):
    with open(chemin_du_fichier, 'w', encoding='utf-8') as fichier:
        fichier.write(nouveau_texte)

def modif_code(code):
    return code.replace("```python", "").replace("```", "").strip()

# Exemple d'utilisation
if __name__ == "__main__":

    client = ollama.Client()
    # Define the model and the input prompt
    model = "codewriter"

    while True: 
            
        prompt =  input("Quel code voulez-vous ?: ")

        # Send the query to the model
        response = client.generate(model=model, prompt=prompt)

        # Print the response from the model
        print("Response from Ollama:")
        print(response.response)

        # Spécifier le fichier à modifier
        fichier_python = "test/autocoded.py"

        striped = modif_code(response.response)
        
        # Modifier le fichier
        modifier_fichier_python(fichier_python, striped)
        
        # Recharger le module pour prendre en compte les changements
        importlib.reload(autocoded)
        
        print("Appel :")
        autocoded.my_function()  # Affiche le nouveau résultat
