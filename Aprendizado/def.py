def cadastro_pessoais():
  nome = input("Digite seu nome: ").strip().title()
  idade = int(input("Qual seria sua idade? "))
  dados_pessoais = {"Solicitante": nome,
  "Idade": idade}
  return nome
def fechar_app():
  print("Saindo do applicativo...")
while True:
  print("[1] Dados pessoais / [2] Sair")
  opcao = input("Escolha uma opçao acima ")
  if opcao == "1":
    cadastro_pessoais()
  elif opcao == "2":
    fechar_app()
    break
  else:
    print("opção invalida")
def cadastrar_informações():
  nome = input("Insira seu nome: ")
  while True:
    idade = int(input("Insira sua idade: "))
    if idade > 18:
      print("Dados cadastrados!")
      break
def cadastrar_denuncias():
  if nome == None:
    print("Cadastre primeiro seus dados")
    return nome
  chamados = {}
  prefixo = "AAA"
  contador = 1
  while True:
      codigo = f"{prefixo}{contador:04d}"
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
