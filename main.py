#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, "r", encoding="utf8") as f:
        for line in f:
            # Split sur ';' et conversion en float
            valeurs = list(map(float, line.strip().split(";")))
            l.append(valeurs)
    return l


def get_list_k(data, k):
    return data[k]

def get_first(l):
    return l[0] if l else None

def get_last(l):
    return l[-1] if l else None

def get_max(l):
    return max(l) if l else None

def get_min(l):
    return min(l) if l else None

def get_sum(l):
    return sum(l) if l else None

#### Fonction principale


def main():
    data = read_data(FILENAME)
    print("Contenu du fichier :")
    for i, l in enumerate(data[:5]):  # afficher seulement les 5 premières lignes
        print(f"{i}: {l}")

    k = 2
    print(f"\nÉlément à l'indice {k} :", get_list_k(data, k))

    # Exemple sur une sous-liste numérique
    if data and len(data) > k:
        # On split maintenant sur le point-virgule
        valeurs = list(map(float, data[k].split(";")))
        print("Premier :", get_first(valeurs))
        print("Dernier :", get_last(valeurs))
        print("Max :", get_max(valeurs))
        print("Min :", get_min(valeurs))
        print("Somme :", get_sum(valeurs))


if __name__ == "__main__":
    main()
