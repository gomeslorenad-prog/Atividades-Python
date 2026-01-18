valor_casa = float(input("Valor da casa: R$ "))
salario = float(input("Salário do comprador: R$ "))
anos = int(input("Quantos anos para pagar: "))

prestacao = valor_casa / (anos * 12)
limite = salario * 0.30

print(f"Prestação mensal: R$ {prestacao:.2f}")

if prestacao <= limite:
    print("Empréstimo APROVADO")
else:
    print("Empréstimo NEGADO")
