import datetime
menu = ""
chamados = {}
#apresentação
print("ZELADORIA SISTEM")
print("Sistema de controle de solicitações ligado a zeladoria do bairro!")

#menu

print(f"""[1] Dados pessoais
[2] Cadastrar denuncia
[3] Consultar denuncia
[4] Complementar denuncia
[5] Reservado""")

print(f"Escolha umas das opções acima: ")
menu = input("")
if menu == 1:
  nome = input("Insira seu nome: ")
  while True:
    idade = int(input("Insira sua idade: "))
    if idade < 18:
      print("Para solicitações é necessario ser maior de idade!")
    else:
      break
elif menu == 2:
#chamado
chamados = {}
prefixo = "AAA"
contador = 1
while True:
  codigo = f"{prefixo}{contador:04d}"

#solicitações
  data = input("Insira a data que a sua solicitação será registrada: ex: 01/01/2026 ")
  horario = input("Insira horario que a sua solicitação será registrada: ex: 08:00 ")
  local = input("Insira o endereço do local para averiguação: ex: Rua Caetes ")
  descritivo = input("Insira o problema, bem descrito para melhor entendimento: ")

  chamados[codigo] = {"solicitante": nome,
              "data": data,
              "horario": horario,
              "local": local,
              "descritivo": descritivo
           }
  contador += 1
  sair = input("Para finalizar o chamado digite 'sair: ").strip().lower()
  if sair == "sair":
    break

print("Solicitação registrada conforme informações: ")
print(chamados)
elif menu = 3:
  print(f"Chamados regitrados: ")
  print(chamados)
elif menu = 4:
  atualizar = input("Qual chamado deseja atualizar! ")
  if atualizar in chamados[codigo]:
    print(f"Atualize o que for necessario no chamado {chamados[codigo]}")
    chamados[codigo] = {"solicitante": nome,
                  "data": data,
                  "horario": horario,
                  "local": local,
                  "descritivo": descritivo
               }
  else:
  print(f"codigo {atualizar} nao encontrado.")
  break
elif menu = 5:
  sair = input("Opção usada para fechar o programa por enquanto, digite 'sair' para fecha: ").strip().lower()
    if sair == "sair":
      break