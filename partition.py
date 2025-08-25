#!/bin/env python3
import numpy as np
import read_data 

def partitionner( cities_names : list, root_name : str, adj_cities : list, nbp:int ):
    """Calcule une partition du graphe pour le calcul de la distance
       d'une ville racine aux autres villes connectées.
       
       Attention, les sous-graphes obtenus ne sont pas nécessairement connexes !

    :param cities_names: Les noms des villes
    :type cities_names: Une liste de chaîne de caractères
    :param root_name: Le nom de la ville racine (ville de départ)
    :type root_name: Une chaîne de caractère
    :param adj_cities: Une liste de liste des villes connectées à chaque ville
    :type adj_cities: Une liste de liste
    :return Une liste des villes par rang et le rang attribué à chaque ville
    """
    nb_cities : int = len(cities_names)
    nb_cities_per_proc = nb_cities//nbp
    additional_cities  = nb_cities%nbp
    # On trie les villes en suivant une approche par front :
    new_front = [cities_names.index(root_name)]
    i_sorted_cities = [new_front[0]]
    while len(new_front) > 0:
        old_front = new_front
        new_front = []
        for i_city in old_front:
            for b in adj_cities[i_city]:
                if not b in i_sorted_cities:
                    new_front.append(b)
                    i_sorted_cities.append(b)
    i_sorted_cities = np.array(i_sorted_cities)
    i_cities_per_rank = []
    distribution = -np.ones(nb_cities, dtype=np.int32)
    index = 0
    for p in range(nbp):
        if p < additional_cities:
            i_cities_per_rank.append(i_sorted_cities[index:index+nb_cities_per_proc+1])
            index += nb_cities_per_proc+1
        else:
            i_cities_per_rank.append(i_sorted_cities[index:index+nb_cities_per_proc])
            index += nb_cities_per_proc
        for irank in i_cities_per_rank[-1]:
            distribution[irank] = p
    
    return i_cities_per_rank, distribution

def compute_distances(ville_depart : str):
    """Calcule la carte des distances entre la ville de départ et toutes les autres villes 
       en utilisant la longueur des trajets en suivant les différentes routes qui les connectent. 
       Par simplification, on suppose que ces routes sont accessibles dans les deux sens (graphe 
       non orienté)
       
       L'algorithme utilisé est l'algorithme de Dijkstra consistant pour calculer la distance d'une
       ville racine à tous les autres en avançant par front en mettant à jour à chaque étape la distance
       minimale trouvée entre une ville et la ville racine puis choisir la ville ayant une distance minimale
       avec la ville de départ pour calculer un nouveau front :
       
       https://fr.wikipedia.org/wiki/Algorithme_de_Dijkstra

    :return: Un tableau contenant les distances entre les différentes villes
    :rtype: Un tableau numpy
    """
    nb_cities = len(read_data.cityName)
    distances = np.full(nb_cities, np.inf, dtype=np.double)
    filtre    = np.full(nb_cities, False)
    for sdeb in range(nb_cities):
        if read_data.cityName[sdeb] is None:
            filtre[sdeb] = True

    sdeb = read_data.cityName.index(ville_depart)
    if filtre[sdeb]:
        raise "Ville non référencée !"
    # Utilisation de l'algorithme de Dijkstra
    nb_visited = np.count_nonzero(filtre)
    visited = np.copy(filtre)
    distances[sdeb] = 0. # Une ville est à distance 0 d'elle-même !
    while nb_visited != nb_cities:
        non_visited = np.argwhere(visited==False)
        av = np.argmin(distances[non_visited])
        a = non_visited[av][0]
        visited[a] = True
        nb_visited += 1
        for ib, b in enumerate(read_data.adjCities[a]):
            if np.isinf(distances[b]) or (distances[b] > distances[a] + read_data.route[a][ib]):
                    distances[b] = distances[a] + read_data.route[a][ib]
    return distances

if __name__ == '__main__':
    read_data.load_data()

    nbp : int = 4

    distributed_cities, distribution = partitionner(read_data.cityName, "Lille", read_data.adjCities, nbp)
    print(f"villes distribuées : {distributed_cities}")
    print(f"Rangs attribués à chaque ville : {distribution}")

    dist = compute_distances("Lille")
    i_marseille = read_data.cityName.index("Marseille")
    print(f"Distance Lille-Marseille : {dist[i_marseille]}")