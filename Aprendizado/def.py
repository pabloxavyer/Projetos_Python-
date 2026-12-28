def cadastro_pessoais():
  nome = input("Digite seu nome: ").strip().title()
  idade = int(input("Qual seria sua idade? "))
  print("Nome salvo na base de dados:" nome)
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
    
