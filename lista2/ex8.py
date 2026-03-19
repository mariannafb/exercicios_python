qtd = int(input("Quantidade de câmeras: "))
preco = float(input("Preço por câmera: "))
instalacao = float(input("Instalação por câmera: "))

total = qtd * (preco + instalacao)

print("Custo total:", total)