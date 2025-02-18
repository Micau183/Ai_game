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
    
    # Extraire le nom de fichier et l'extension
    base_name, ext = os.path.splitext(input_image_path)
    
    # Renommer l'image originale
    backup_image_path = f"{base_name}_backup{ext}"
    os.rename(input_image_path, backup_image_path)
    
    # Sauvegarder l'image sans fond sous le nom initial
    image.save(input_image_path)
    print(f"Image originale sauvegardée sous {backup_image_path}")
    print(f"Image sans fond sauvegardée sous {input_image_path}")
