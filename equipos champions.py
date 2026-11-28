import numpy as np
import matplotlib.pyplot as plt
puntaje = []
equiposx = []
puntosy = []
equipos = np.loadtxt(
    "equiposChampions.csv",
    delimiter = ",",
    skiprows = 1,
    usecols = 0,
    dtype = str
)
datos = np.loadtxt(
    "equiposChampions.csv",
    delimiter = ",",
    skiprows = 1,
    usecols = (2, 3, 4, 5, 6),
)
for i in range(len(equipos)):
    nombre = equipos[i]
    equiposx.append(nombre)
    puntos = datos[i][0] * 3 + datos[i][1]
    puntosy.append(puntos)
    goles = datos[i][3] - datos[i][4]
    puntaje.append((nombre, int(puntos), int(goles)))

np.savetxt(
    "tabla_posiciones.csv",
    puntaje,
    delimiter = ",",
    fmt = "%s",
    header = "Equipo,Puntos totales,Diferencia de goles",
    comments = "",
    encoding = "utf-8"
)
plt.bar(equiposx, puntosy, color = "steelblue")
plt.title("Puntaje total de los eqipos en la Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation = 90)
plt.savefig("puntaje_eqipos.png",
     dpi = 300,
     bbox_inches = "tight")