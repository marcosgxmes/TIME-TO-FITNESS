from getpass import getpass  # OCULTAR SENHA AO DIGITAR


# FUNÇÃO QUE EXIBE O FORMULÁRIO DE CADASTRO DE UM NOVO USUÁRIO E RETORNA UMA LISTA COM OS DADOS
def form_register() -> dict:
  print('-' * 31)
  print('    TTFIT - TIME TO FITNESS')
  print('-' * 31)
  
  name = input('\n\nNome: ')
  email = input('Email: ')
  password = getpass('Senha: ')   
  height = float(input('Altura: ').replace("," , "."))
  weight = float(input('Peso: ').replace("," , "."))
  objective = int(input('Objetivo:\n1 - Hipertrofia,\n2 - Emagrecer:\n'))

  user = {
    "name": name,
    "email": email,
    "password": password,
    "height": height,
    "weight": weight,
    "objective": objective
  }
  
  return user

  
# FUNÇÃO QUE VERIFICA O PREENCHIMENTO CORRETO DOS CAMPOS OBRIGATÓRIOS E RETORNO UM BOOLEANO
def valid_data(user) -> bool:
    if user['name'] == "" or user['email'] == "" or user['password'] == "":
        print("Erro: nome, e-mail e senha são obrigatórios.")
        return False

    if "@" not in user['email']:
        print("Erro: e-mail inválido.")
        return False
    return True
 
 