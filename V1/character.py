import pygame
import json
import inspect



class Serializable:
    """ Classe parente qui ajoute une méthode `to_json()` à toutes les classes héritées. """
    def to_json(self):
        """ Convertit l'objet en JSON, en ajoutant le nom de la classe. """
        obj_dict = {"class_name": self.__class__.__name__}  # Ajoute le nom de la classe
        obj_dict.update(self.__dict__)  # Ajoute les attributs normaux
        return json.dumps(obj_dict, default=self._custom_serializer, indent=4)

    def _custom_serializer(self, obj):
        """ Convertit les objets non sérialisables en un format lisible. """
        if isinstance(obj, pygame.Surface):
            return f"<Surface({obj.get_width()}x{obj.get_height()})>"
        if isinstance(obj, pygame.Rect):
            return {"x": obj.x, "y": obj.y, "width": obj.width, "height": obj.height}
        if hasattr(obj, "__dict__"):
            return obj.__dict__
        return str(obj)  # Fallback pour tout autre objet non géré
    
    @classmethod
    def class_to_json(cls):
        """ Convertit la structure de la classe en JSON, incluant les variables du __init__ et le typage des méthodes. """
        init_signature = inspect.signature(cls.__init__)  # Récupère la signature du __init__
        init_params = [param.name for param in init_signature.parameters.values() if param.name != 'self']  # Exclut 'self'
        
        # Récupérer le typage des méthodes
        methods_info = {}
        for name, method in inspect.getmembers(cls, predicate=inspect.isfunction):
            signature = inspect.signature(method)
            method_params = {param.name: str(param.annotation) if param.annotation != inspect.Parameter.empty else 'Any' 
                             for param in signature.parameters.values() if param.name != 'self'}
            return_annotation = str(signature.return_annotation) if signature.return_annotation != inspect.Signature.empty else 'None'
            methods_info[name] = {
                "parameters": method_params,
                "return_type": return_annotation
            }

        class_info = {
            "class_name": cls.__name__,
            "parent_classes": [base.__name__ for base in cls.__bases__ if base.__name__ != "object"],  # Classes parentes (sauf "object")
            "init_variables": init_params,  # Variables du __init__
            "methods": methods_info  # Informations sur les méthodes et leur typage
        }
        return json.dumps(class_info, indent=4)


class Character(Serializable):
    def __init__(self, name, image_path):
        self.name= name
        self.image = pygame.image.load(image_path)  # Chargement de l'image
        self.rect = pygame.Rect(0, 0, 50, 50)  # Position et taille par défaut

    def draw(self, screen):
        """ Dessine le personnage à l'écran """
        screen.blit(self.image, self.rect)  # Afficher l'image du personnage

    def get_position(self):
        """ Renvoie la position actuelle du personnage """
        return self.rect.x, self.rect.y

    def set_position(self, position):
        self.rect = pygame.Rect(position.x, position.y, position.width, position.height)
    

class Inventory(Serializable):
    """ Gère une collection d'éléments (attaques, objets, etc.) """
    def __init__(self):
        self.elements = []  # Liste des éléments

    def add_element(self, element):
        """Ajoute un élément à l'inventaire"""
        self.elements.append(element)

    def remove_element(self, element):
        """Supprime un élément de l'inventaire s'il est présent"""
        if element in self.elements:
            self.elements.remove(element)

    def list_elements(self):
        """Renvoie la liste des noms des éléments"""
        return [element.name for element in self.elements]


class Element(Serializable):
    """ Élément de base (peut être une attaque, un objet, etc.) """
    def __init__(self, name):
        self.name = name

# data = {
#     "Character": Character.class_to_json(),
#     "Inventory": Inventory.class_to_json(),
#     "Element": Element.class_to_json(),
# }

# with open("game_data.json", "w") as file:
#     json.dump(data, file, indent=4)

# print("Données enregistrées dans game_data.json")