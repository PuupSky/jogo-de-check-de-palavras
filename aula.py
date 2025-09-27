key = "senha"
print("Sua vez player 1, lembrando que vc é o player 1, tem que ganhar: ")
keydigita= input("vai player 1 vai:")
jogador1= input("insira seu nome jogador 1")
jogador2= input("isnira seu nome jogador 2")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
keydigita = input("jogador 2, faça sua tentativa: ")
tentativasp1= 0
tentativasp2= 0

while keydigita != key:
    print("oh dang it, é o p1")
    tentativasp2 = tentativasp2 + 1
    keydigita = input(" Digite a senha : ")

print(f"que cagadaaa {jogador1} você ganhou com {tentativasp1} tentativas")

print ("TABELA")
print(f"{jogador1} = {tentativasp1}  tentativas")
print(f"{jogador2} = {tentativasp2} tentativas")

if(tentativasp1 > tentativasp2):
    print("Parabens jogador 2 ganhou na cagada")
elif(tentativasp1 < tentativasp2):
     print("Parabens jogador 1 ganhou como deveria")
else:
    print("Empate")