nome = input("Digite o nome do aluno: ")
notas = []
for i in range(4):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

media = sum(notas) / 4

print(f"Média: {media:.2f}")

if media >= 7:
    print(f"{nome} foi Aprovado!")
else:
    print(f"{nome} foi Reprovado!")
