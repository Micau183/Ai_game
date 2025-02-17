from PIL import Image
import os

def remove_background(input_image_path):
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
    
    # Extraire le nom de fichier sans extension
    base_name = os.path.splitext(input_image_path)[0]
    
    # Créer le nom de fichier de sortie en ajoutant "wbg" avant l'extension
    output_image_path = f"{base_name}_wbg.png"
    
    # Sauvegarder l'image modifiée
    image.save(output_image_path)
    print(f"Image sauvegardée sous {output_image_path}")

