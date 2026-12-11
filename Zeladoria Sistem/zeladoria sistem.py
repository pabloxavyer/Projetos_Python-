import datetime
#apresentação
print("ZELADORIA SISTEM")
print("Sistema de controle de solicitações ligado a zeladoria do bairro!")

#cadastro
nome = input("Insira seu nome: ")
while True:
  idade = int(input("Insira sua idade: "))
    if idade < 18:
      print("Para solicitações é necessario ser maior de idade!")
    else:
      break

#solicitações
data = input("Insira a data que a sua solicitação será registrada: ex: 01/01/2026")
  if data < datetime.date.today:
    print("A data inserida corresponde a dia(s) anterior(es)!")
horario = input("Insira horario que a sua solicitação será registrada: ex: 08:00")
local = input("Insira o endereço do local para averiguação: ex: Rua Caetes ")
descritivo = input("Insira o problema, bem descrito para melhor entendimento: ")

problema = {"data": data,
            "horario": horario,
            "local": local,
            "descritivo": descritivo
           }
print(problema)
