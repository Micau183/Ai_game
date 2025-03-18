from character import Character, Element, Inventory


class ListePokemonAttack(Inventory):
    """ Hérite d'Inventory pour stocker les attaques uniquement """
    def __init__(self):
        super().__init__()  # Appelle le constructeur de Inventory


class PokemonAttack(Element):
    """ Hérite de Element pour gérer les attaques """
    def __init__(self, name, damage):
        super().__init__(name)
        self.damage = damage

    def use_attack(self):
        """ Retourne les dégâts de l'attaque """
        return self.damage


class Pokemon(Character):
    def __init__(self, name, image_path, type_pokemon, level=1):
        super().__init__(name, image_path) 
        self.type_pokemon = type_pokemon  
        self.level = level 
        self.hp = level * 10  
        self.attacks = ListePokemonAttack() # SUPER IMPORTANT, la liste d'attaque du pokemon est une instance de ListeAttack

    def level_up(self):

        self.level += 1
        self.hp = self.level * 10
        print(f"{self.name} level up to {self.level} !")

    def pokemonAttack(self, target, attack_name):
        attack = next((atk for atk in self.attacks.elements if atk.name == attack_name), None)
        if attack:
            damage = attack.use_attack()
            target.hp -= damage
            print(f"{self.name} use {attack.name} on {target.name} and inflict {damage} damages !")
        else:
            print(f"{self.name} don't know this attack.")




pikachu = Pokemon("Pikachu", "V1/characters/orange_cat.png", "Électrik")
salameche = Pokemon("Salamèche", "V1/characters/orange_cat.png", "Feu")

# Création et ajout d'attaques
eclair = PokemonAttack("Éclair", 15)
flammeche = PokemonAttack("Flammèche", 10)

pikachu.attacks.add_element(eclair)
pikachu.attacks.add_element(flammeche)
pikachu.attacks.add_element(PokemonAttack("Vive-Attaque", 30))

# Pikachu attaque Salamèche avec Éclair
pikachu.attack(salameche, "Éclair")

print(f"PV de {salameche.name} restants : {salameche.hp}")

# 📌 Affichage du JSON récapitulatif
print(pikachu.to_json())
print(Pokemon.class_to_json())
