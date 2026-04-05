Pesquisa de satisfação do cliente 

Este programa foi desenvolvido com o intuito de pesquisa de satisfação onde as notas 1 é excelente 2 bom e 3 ruim e usa a extrutura de repetição For.

extrutura:
nome 
idade
opinião sobre atendimento

Ao final programa informa quantidade de
excelente
ruim

codigo principal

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
