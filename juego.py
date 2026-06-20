import random

print("Hola jugadores, por favor ingresad vuestros nombres")

nombre1 = input("Jugador 1:")
nombre2 = input("jugador 2:")


vida_jugador1 = 100
print(nombre1, vida_jugador1)
    
vida_jugador2 = 100
print(nombre2, vida_jugador2)

while vida_jugador1 > 0 and vida_jugador2 > 0:
     print("Nuevo turno")
     
     # Turno del jugador 1
     
     accion1 = input(f"{nombre1} elige 1 = Atacar / 2 = Curarte: ")

     if accion1 == "1":
         daño_jugador1 = random.randint(8, 15)
         vida_jugador2 -= daño_jugador1
         print(nombre1, "ataca y hace", daño_jugador1, "de daño")
            
     elif accion1 == "2":
         vida_jugador1 += 10
         print(nombre1, "se ha curado")
         
         
     if vida_jugador1 > 100:
         vida_jugador1 = 100
         
     #Turno del jugador 2
     
     accion2 = input(f"{nombre2} elige 1 = Atacar / 2 = Curarte: ")

     if accion2 == "1":
         daño_jugador2 = random.randint(8, 15)
         vida_jugador1 -= daño_jugador2
         print(nombre2, "ataca y hace", daño_jugador2, "de daño")
            
     elif accion2 == "2":
         vida_jugador2 += 10
         print(nombre2, "se ha curado")
         
         
     if vida_jugador2 > 100:
         vida_jugador2 = 100

    #Mostrar vidas
     print(nombre1, "vida:", vida_jugador1)
     print(nombre2, "vida:", vida_jugador2)

    #Final del juago

if vida_jugador1 <= 0 and vida_jugador2 <= 0:
         print("Empate")
     
elif vida_jugador1 <= 0:
       print("Has ganado", nombre2)
    
elif vida_jugador2 <= 0:
        print("Has ganado", nombre1)
