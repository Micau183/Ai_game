
class CodeGenerator:
    def __init__(self, nom, path):
        self.file_to_modify = "V1/ui.py"
        self.nom = nom
        self.path = path

    def modifier_fichier_python(self, critere, remplacement):
        """
        Modifie les lignes dans un fichier Python en fonction d'un critère donné.

        :param nom_fichier: Le chemin du fichier Python à modifier.
        :param critere: Une fonction qui retourne True pour les lignes à modifier.
        :param remplacement: Une fonction qui génère la nouvelle ligne.
        """
        with open(self.file_to_modify, 'r') as fichier:
            lignes = fichier.readlines()

        nouvelles_lignes = []
        for ligne in lignes:
            if critere(ligne):  # Vérifie si la ligne correspond au critère
                nouvelles_lignes.append(remplacement(ligne))  # Modifie la ligne
            else:
                nouvelles_lignes.append(ligne)  # Conserve la ligne telle quelle

        with open(self.file_to_modify, 'w') as fichier:
            fichier.writelines(nouvelles_lignes)

    def create_character(self):

        def critere(ligne):
            return "#create_more_character" in ligne
        
        def remplacement(ligne):
            return (
                f"        {self.nom} = Character('{self.nom}', '{self.path}')\n"
                f"        self.created_characters[{self.nom}.name] = {self.nom}\n"
                "        "
                "        #create_more_character"
            )

        #create_more_character"
        
        self.modifier_fichier_python(critere, remplacement)

    