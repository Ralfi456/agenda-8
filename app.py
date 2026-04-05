excelente = 0
ruim = 0

for i in range(10):
    nome = input("Nome: ")
    idade = int(input("Idade: "))

    print("Opinião: 1-EXCELENTE  2-BOM  3-RUIM")
    opiniao = int(input("Digite sua opinião: "))

    if opiniao == 1:
        excelente += 1
    elif opiniao == 3:
        ruim += 1

print("Total EXCELENTE:", excelente)
print("Total RUIM:", ruim)
