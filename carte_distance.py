import time
import numpy as np
import read_data 

def compute_distances():
    """Calcul la carte des distances entre les différentes villes en utilisant la longueur
       des trajets en suivant les différentes routes qui les connectent. Par simplification,
       on suppose que ces routes sont accessibles dans les deux sens (graphe non orienté)
       
       L'algorithme utilisé est l'algorithme de Dijkstra consistant pour calculer la distance d'une
       ville racine à tous les autres en avançant par front en mettant à jour à chaque étape la distance
       minimale trouvée entre une ville et la ville racine puis choisir la ville ayant une distance minimale
       avec la ville de départ pour calculer un nouveau front :
       
       https://fr.wikipedia.org/wiki/Algorithme_de_Dijkstra

    :return: Un tableau contenant les distances entre les différentes villes
    :rtype: Un tableau numpy
    """
    nb_cities = len(read_data.cityName)
    distances = np.full((nb_cities,nb_cities), np.inf, dtype=np.double)
    filtre    = np.full(nb_cities, False)
    for sdeb in range(nb_cities):
        if read_data.cityName[sdeb] is None:
            filtre[sdeb] = True

    for sdeb in range(nb_cities):
        if filtre[sdeb]:
            continue
        # Utilisation de l'algorithme de Dijkstra
        nb_visited = np.count_nonzero(filtre)
        visited = np.copy(filtre)
        distances[sdeb,sdeb] = 0. # Une ville est à distance 0 d'elle-même !
        while nb_visited != nb_cities:
            non_visited = np.argwhere(visited==False)
            av = np.argmin(distances[sdeb,non_visited])
            a = non_visited[av][0]
            visited[a] = True
            nb_visited += 1
            for ib, b in enumerate(read_data.adjCities[a]):
                if np.isinf(distances[sdeb,b]) or (distances[sdeb,b] > distances[sdeb,a] + read_data.route[a][ib]):
                    distances[sdeb,b] = distances[sdeb,a] + read_data.route[a][ib]
    return distances

# PROGRAMME PRINCIPAL
if __name__ == '__main__':
    read_data.load_data()

    t1 = time.time()
    dist = compute_distances()
    t2 = time.time()
    print(f"Temps calcul des distances : {t2-t1} secondes.")
    print(dist)

    i_lille     = read_data.cityName.index("Lille")
    i_marseille = read_data.cityName.index("Marseille")
    i_paris     = read_data.cityName.index("Paris")

    print(f"Distance Lille-Marseille : {dist[i_lille,i_marseille]}")
    print(f"Distance Lille-Paris : {dist[i_lille,i_paris]}")
    print(f"Distance Paris-Marseille : {dist[i_paris,i_marseille]}")
