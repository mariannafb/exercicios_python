import math
a = int(input("Insira o valor do primeiro lado do triângulo em metros: "))
b = int(input("Insira o valor do segundo lado do triângulo em metros: "))
c = int(input("Insira o valor do terceiro lado do triângulo em metros: "))

print("Triangulo isosceles - ", a == b or a == c or b == c )
print("Triangulo escaleno - ", a != b != c )
print("Triangulo isosceles - ", a == b == c)

p = (a + b + c) / 2
area = math.sqrt(p * (p - a) * (p - b) * (p - c))

print(f"Área do triangulo utilizando a fórmula de Heron: {area:.2f}m²")