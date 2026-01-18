area = float(input("Informe a área a ser pintada (m²): "))

litros = area / 3
latas = int(litros // 18)

if litros % 18 != 0:
    latas += 1

preco = latas * 80

print(f"Quantidade de latas: {latas}")
print(f"Preço total: R$ {preco:.2f}")
