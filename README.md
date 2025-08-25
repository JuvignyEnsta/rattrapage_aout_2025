# OS 202 : Examen machine de rattrapage 2025

**Mardi 26 Août 2025**

On s'intéresse ici à calculer la distance minimale entre diverses villes connectées par des routes dont on connaît la longueur entre villes voisines. On représente cela à l'aide d'un graphe dont les sommets sont les villes et les arêtes les routes pour lesquelles on a attribué un poids qui correspond à la longueur de la route en km entre deux villes.

**Note 1** : Les algorithmes fournis ne sont pas optimisés à dessein, afin de conserver un code clair et compréhensible. En particulier, on aurait pu ne calculer que la moitié de la matrice représentant la carte des distances en observant que cette matrice est symétrique. Mais il ne faudra pas à optimiser ceci pour cet examen.

**Note 2** : On rendra un petit rapport sous forme markdown, pdf ou word/openoffice en plus des fichiers Python mettant en œuvre les algorithmes demandés.

## Préambule

- Donner le nombre de cœurs de calcul *physique* présents sur la machine sur laquelle vous aller exécuter vos programmes parallèles.

- Quelle est la différence entre les cœurs logiques et les cœurs physiques ?

- Pourquoi est-il important de connaître le nombre de cœurs physiques plutôt que de se contenter du nombre de cœurs logiques ?

## Parallélisation du calcul de la carte des distances

En utilisant le fichier python `carte_distance.py`, parallélisez avec MPI l'algorithme calculant la matrice de la carte des distances entre les villes en distribuant cette matrice sur les différents processus. 

**Hypothèse** : On suppose ici que le nombre de processus est bien inférieur au nombre de villes contenues dans le graphe.

- Dans quelle catégorie d'algorithme parallèle peut-on ranger cet algorithme ?

- Doit-on s'attendre à une bonne accélération ? Pourquoi ?

- Calculer l'accélération effective obtenue et présentez la dans un tableau (et accessoirement à l'aide d'un graphe si vous en avez envie).

## Parallélisation du calcul de la distance d'une ville aux autres villes

On veut maintenant paralléliser une version de l'algorithme qui permet de calculer uniquement la distance d'une ville à toutes les autres.

- Pourquoi ne peut-on plus utiliser la parallélisation précédente (question triviale, il n'y a pas de piège !) ?

L'idée pour paralléliser le code qu'on peut trouver dans `partition.py` est de remarquer que si on connaît pour un sous-graphe $G_{s}$ la longueur du chemin entre tous les nœuds de $G_{s}$, on peut calculer la distance d'un nœud r n'appartenant pas à ce sous-graphe avec les nœuds $n_{i}$ de ce sous-graphe à l'aide de :

$$
d(r,n_{i}) = \min_{f\in \mathcal{F}(r)} \left(d(r,f) + d(f,n_{i})\right)
$$

où $\mathcal{F}(r)$ sont les nœuds de $G_{s}$ atteignables en suivant un chemin par $r$ (en passant éventuellement par d'autres sous-graphes autres que $G_{s}$).

- **Au choix** : Ecrire l'algorithme parallélisé sous forme de pseudo-code ou bien mettre en œuvre directement cet algorithme en modifiant le fichier python `partition.py`.

**Remarque** : L'algorithme demandé dans cette partie est bien plus coûteux que la version séquentielle, mais permet de mettre en place un algorithme qui sera utile dans la prochaine partie. Il est donc inutile de calculer ici une quelconque accélération !

## Parallélisation à deux niveaux du calcul de la carte des distances 

On veut de nouveau calculer une carte des distances entre les différentes villes représentées dans un graphe.

**Hypothèse** : On suppose ici que le nombre de processus est bien supérieur au nombre de villes représentées dans le graphe.

- Ecrivez sans le détailler un algorithme décrivant votre stratégie qui utilisera les deux dernières sections pour paralléliser le code lorsque le nombre de processus est $N$ fois plus grand que le nombre de villes contenues dans le graphe

**BONUS** : Pour ceux pour qui l'algorithmie parallèle n'a plus aucun secret, essayer de mettre en œuvre cet algorithme dans un fichier python !

