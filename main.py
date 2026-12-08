from rpg import Personagem, Inimigo, Guerreiro, Mago, Arqueiro

g1 = Guerreiro("Luc", 30, 1, 20)
g2 = Guerreiro("Ann", 30, 2, 25)
g3 = Guerreiro("Rex", 30, 1, 20)

m1 = Mago("Max", 35, 2, 25)
m2 = Mago("Josh", 30, 1, 20)
m3 = Mago("Violet", 40, 3, 30)

a1 = Arqueiro("Charles", 30, 1, 10)
a2 = Arqueiro("Rose", 35, 2, 15)

i1 = Inimigo("Goblin", 20)
i2 = Inimigo("Dragão", 150)

personagens = [g1, g2, g3, m1, m2, m3, a1, a2]

for p in personagens:
    p.atacar(i2)

print(i2)

try:
    p1 = Arqueiro("Lean", -5, 1, 5)
except ValueError as erro:
    print(f"Erro: {erro}")

print("Continua!")

try:
    p2 = Guerreiro("", 30, 1, 20)
except ValueError as erro:
    print(f"Erro: {erro}")

print("Continua!")

try:
    p3 = Mago("Leo", 30, 0, 20)
except ValueError as erro:
    print(f"Erro: {erro}")

print("Continua!")

try:
    p4 = Inimigo("Slime", -3)
except ValueError as erro:
    print(f"Erro: {erro}")

print("Continua!")

print("Fim do programa!")