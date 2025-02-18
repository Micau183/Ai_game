
import requests
import os
import postprocess 

from PIL import Image
import io
import base64

class ImageProcessor:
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
            postprocess.remove_background("V1/characters/"+self.name+".png")

        