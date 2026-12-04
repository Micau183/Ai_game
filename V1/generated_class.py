from character import Character, Element, Inventory, Serializable


class Amphibian(Character):
    def __init__(self, name, image_path, habitat):
        super().__init__(name, image_path)
        self.habitat = habitat  # Specifique à l'amphibiène
        self.diet = []  # Liste des aliments preferes

    def adapt_to_environment(self):
        """ Adaptation de l'amphibiène à son environnement """
        print(f"{self.name} adapte son comportement pour {self.habitat}")

    def eat(self, food):
        """ Mange une nourriture specifique """
        if food in self.diet:
            print(f"{self.name} mange {food}")
        else:
            print(f"{self.name} ne mange pas {food}")


class Herbivore(Element):
    """ Herite de Element pour gerer les aliments preferes des amphibiennes """
    def __init__(self, name, diet):
        super().__init__(name)
        self.diet = diet  # Liste des aliments preferes


class Carnivore(Element):
    """ Herite de Element pour gerer les proies preferees des amphibiennes """
    def __init__(self, name, prey):
        super().__init__(name)
        self.prey = prey  # Proie preferee
#create_more_class 
