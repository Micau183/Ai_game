
import requests
import os
import postprocess 

from PIL import Image
import io
import base64

class ImageGenerator:
    def __init__(self, name="orange_cat", prompt="an orange cat", width=64, height=64):
        self.result = None  # Stocke le résultat du traitement
        
        self.url = "https://api.retrodiffusion.ai/v1/inferences"
        self.method = "POST"
        self.prompt = prompt
        self.name = name
        self.width = width
        self.height = height
        
        self.payload = {
            "model": "RD_CLASSIC",
            "width": self.width,
            "height": self.height,
            "prompt": self.prompt,
            "num_images": 1
        }
        self.headers = {
                    "X-RD-Token": "rdpk-1ad68c75d7ad44ab0a487c0cc482ba6e",
            }
    
    def remove_background(self, input_image_path):
        # Ouvre l'image
        image = Image.open(input_image_path)
        
        # Convertir l'image en mode RGBA (pour avoir un canal alpha pour la transparence)
        image = image.convert("RGBA")
        
        # Récupère les pixels de l'image
        pixels = image.load()
        
        # Choisir la couleur de fond comme la couleur du pixel en haut à gauche
        background_color = pixels[0, 0][:3]  # Récupère la couleur RGB du pixel en haut à gauche
        
        # Remplacer la couleur de fond par la transparence
        for i in range(image.width):
            for j in range(image.height):
                if pixels[i, j][:3] == background_color:  # Compare la couleur sans tenir compte de l'alpha
                    pixels[i, j] = (0, 0, 0, 0)  # Remplace par la transparence (0,0,0,0)
        
        # Extraire le nom de fichier et l'extension
        base_name, ext = os.path.splitext(input_image_path)
        
        # Renommer l'image originale
        backup_image_path = f"{base_name}_backup{ext}"
        os.rename(input_image_path, backup_image_path)
        
        # Sauvegarder l'image sans fond sous le nom initial
        image.save(input_image_path)
        print(f"Image originale sauvegardée sous {backup_image_path}")
        print(f"Image sans fond sauvegardée sous {input_image_path}")

    def generate_image(self):
        if self.name== "orange_cat":
            print("skip")
        else:
            response = requests.request(self.method, self.url, headers=self.headers, json=self.payload)

            a = response.json()



            # Base64 string
            base64_string = a["base64_images"][0]

            print(a["base64_images"][0])
            # Décodage de la chaîne base64
            image_data = base64.b64decode(base64_string)

            # Ouverture de l'image
            image = Image.open(io.BytesIO(image_data))

            # Enregistrer l'image dans un fichier
            image.save("V1/characters/"+self.name+".png")  # Tu peux changer le nom du fichier ou le format selon tes besoins
            self.remove_background("V1/characters/"+self.name+".png")



