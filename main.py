from menus import main_menu, user_menu
from crud_user import login, register_user_csv
from utils import clear_console
from forms import form_register, valid_data

from csv_to_mysql import upload_users_csv

from getpass import getpass  # OCULTAR SENHA AO DIGITAR


# FUNÇÃO PRINCIPAL QUE INICIA O SISTEMA
def main():
  option = main_menu()
  
  match option:
    case 1:
      print('-' * 31)
      print('    TTFIT - TIME TO FITNESS')
      print('-' * 31)
      
      email = input('\n\nEmail: ')
      password = getpass('Senha: ')
      credentials = (email, password)
      
      authenticated = login(credentials)
      print(authenticated)
      
      if authenticated:
        user_menu(authenticated)
      else:
        clear_console()
        print('[!ERRO] - Email ou senha incorretos!\n\n')     
    case 2:     
      user = form_register()
      
      if valid_data(user):
          register_user_csv(user)
          csv_to_mysql = upload_users_csv()
          if csv_to_mysql: user_menu(user)              
      else: 
        print('[!ERRO] - Não foi possivel criar sua conta, tenta novamente mais tarde')
  
if __name__ == '__main__':
  main()