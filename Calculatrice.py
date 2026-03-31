"""
Module pour dessiner un sapin de Noël.

Ce module contient une fonction pour afficher un sapin de Noël
en utilisant des caractères ASCII.
"""

def dessiner_sapin(hauteur):
    """
    Dessine un sapin de Noël de hauteur donnée.

    Args:
        hauteur (int): La hauteur du sapin (nombre d'étages).

    Returns:
        None: Affiche le sapin dans la console.
    """
    for i in range(1, hauteur + 1):
        espaces = ' ' * (hauteur - i)
        etoiles = '*' * (2 * i - 1)
        print(espaces + etoiles)
    # Tronc
    espaces_tronc = ' ' * (hauteur - 1)
    print(espaces_tronc + '|')

if __name__ == "__main__":
    hauteur = int(input("Entrez la hauteur du sapin : "))
    dessiner_sapin(hauteur)