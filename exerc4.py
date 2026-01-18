A = float(input("Digite o lado A: "))
B = float(input("Digite o lado B: "))
C = float(input("Digite o lado C: "))

if A + B > C and A + C > B and B + C > A:
    print("Os valores podem formar um triângulo.")
else:
    print("Os valores NÃO podem formar um triângulo.")
