import numpy as np

# La liste qui contient les noms des villes.
# Pour une ville de code i, cityName[i] sera le nom de la ville i.
cityName = None

# La liste qui contient les coordonnées des villes.
# Pour une ville de code i, cityCoord[i][0] et cityCoord[i][1]
# représentent les coordonnées de la ville i
cityCoord = None

# La liste qui décrit les routes :
# pour une ville de code i adjCities[i] doit être une liste contenant
# les villes voisines de i de telle sorte que adjCities[i][j] est le
# code de la j-eme ville voisine de i.
# Chaque ville a au plus 10 ville voisines
adjCities = None

# Le liste qui décrit les longueurs des routes :
# routes[i][j] contient la longueur de la route de la ville de code i
# Ã  sa j-eme ville voisine adjCities[i][j]
route = []

def initData (maxCode, maxAdj) :
	global cityName, cityCoord, adjCities, route

	cityName = [""] * (maxCode+1)
	cityCoord = -np.ones(((maxCode+1),2), dtype=np.double)
	adjCities = np.empty((maxCode+1), dtype=list)
	route = [0] * (maxCode+1)
	for i in range(0, len(cityName), 1) :
		cityName[i] = None
		adjCities[i] = []
		route[i] = [0] * maxAdj

def addRoute(dep, arr, dist) :
	global adjCities, route

	adjCities[dep] += [arr]
	adjCities[arr] += [dep]
	route[dep][len(adjCities[dep])-1] = dist
	route[arr][len(adjCities[arr])-1] = dist


def addCity (name, code, xcoord, ycoord) :
	global cityName, cityCoord

	cityName[code] = name
	cityCoord[code] = [xcoord, ycoord]

def loadRoutes(filename) :
	rts = open(filename, encoding = "utf8")
	route = rts.readline()
	while route != "" :
		items = route.split(";")
		addRoute(int(items[0]), int(items[1]), int(items[2]))
		route = rts.readline()

def loadCities(filename) :
	ct = open(filename, encoding = "utf8")
	city = ct.readline()
	while city != "" :
		items = city.split(";")
		addCity(items[0], int(items[1]), int(items[2]), int(items[3]))
		city = ct.readline()


# Procedure qui charge le contenu des fichiers dans les listes
def load_data() :
	global cityName, cityCoord, adjCities
	initData(232,10)
	loadRoutes("data/routes.csv")
	loadCities("data/cities.csv")
 