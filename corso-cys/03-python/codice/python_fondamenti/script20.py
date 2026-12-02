# SCRIPT 20 - Collezioni fondamentali
frutti = ["pere", "mele", "banane"]       # lista: modificabile e ordinata
coordinate = (45.07, 7.69)                 # tupla: non modificabile
porte = {22, 80, 443, 443}                 # set: elementi unici

frutti.append("arance")
frutti.remove("pere")
print("Frutti:", frutti)
print("Coordinate:", coordinate)
print("Porte uniche:", porte)
print("Numero frutti:", len(frutti))

# Operazioni tra insiemi.
porte_web = {80, 443}
porte_comuni = porte & porte_web
print("Porte web presenti:", porte_comuni)
