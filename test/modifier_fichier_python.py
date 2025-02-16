import exemple
import importlib


def modifier_fichier_python(nom_fichier, critere, remplacement):
    """
    Modifie les lignes dans un fichier Python en fonction d'un critère donné.

    :param nom_fichier: Le chemin du fichier Python à modifier.
    :param critere: Une fonction qui retourne True pour les lignes à modifier.
    :param remplacement: Une fonction qui génère la nouvelle ligne.
    """
    with open(nom_fichier, 'r') as fichier:
        lignes = fichier.readlines()

    nouvelles_lignes = []
    for ligne in lignes:
        if critere(ligne):  # Vérifie si la ligne correspond au critère
            nouvelles_lignes.append(remplacement(ligne))  # Modifie la ligne
        else:
            nouvelles_lignes.append(ligne)  # Conserve la ligne telle quelle

    with open(nom_fichier, 'w') as fichier:
        fichier.writelines(nouvelles_lignes)


# Exemple d'utilisation
if __name__ == "__main__":

    print("Premier appel :", exemple.ma_fonction(5, 4))  # Affiche le résultat initial

    def critere(ligne):
        # Trouver les lignes contenant "#ici"
        return "#ici" in ligne

    def remplacement(ligne):
        # Remplacer la ligne contenant "#ici"
        return "    return a - b #ici\n"

    # Spécifier le fichier à modifier
    fichier_python = "test/exemple.py"
    
    # Modifier le fichier
    modifier_fichier_python(fichier_python, critere, remplacement)
    
    # Recharger le module pour prendre en compte les changements
    importlib.reload(exemple)
    
    print("Second appel :", exemple.ma_fonction(5, 4))  # Affiche le nouveau résultat
