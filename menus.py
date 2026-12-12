from calc_nutritional import *
from crud_user import *
import os            # IMPORT PARA LIMPAR CONSOL

from utils import clear_console


# FUNÇÃO QUE EXIBE O MENU PRINCIPAL
def main_menu() -> int:
	clear_console()

	print('-' * 31)
	print('    TTFIT - TIME TO FITNESS')
	print('-' * 31)

	selecao = int(input(
		"\nEscolha uma opção:\n\n"
		"1 - Fazer login\n"  
		"2 - Cadastrar conta\n\n"
  ))
	clear_console()
	return selecao


# FUNÇÃO QUE EXIBE O MENU PARA USUÁRIOS LOGADOS	
def show_user_menu(name) -> int:
  clear_console()
  
  print('-' * (len(name) + 19) )
  print(f'    Bem-vindo, {name}')
  print('-' * (len(name) + 19) )
  
  selection = int(input(
    '\nSelecione uma opção:\n\n'
		'1 - Calorias por porção\n'
		'2 - Calcular IMC\n'
		'3 - Proteína diária\n'
		'4 - Editar conta\n'
		'5 - Excluir minha conta\n'
		'6 - Sair\n\n'
   ))
  
  return selection 


# FUNÇÃO QUE EXIBE MENSAGEM DE LOGOUT
def user_logout(user):  
  if not user:
    print('[!ERRO] - Nenhum usuário logado')
    return None
  clear_console()
  print(f'Obrigado por usar nosso sistema {user['name']} ❤️\n\n')
  

# FUNÇÃO QUE EXECUTA AS OPÇÕES DO MENU DE USUÁRIOS LOGADOS
def user_menu(user: dict) -> bool:	
	selection = show_user_menu(user['name']) 
					
	match selection:
		case 1:
			clear_console()
			foods = calc_calories()

			if foods:
				print('Quantidade de calorias por porções de 100g:\n')
				for food in foods:					 
					print(f'{food[0]}: {food[1]} kcal')      
     
				option_selected = int(input(f'\n\n1 - Voltar ao menu\n2 - Sair\n'))
				user_menu(user) if option_selected == 1 else user_logout(user)
			else:
				print('[ERRO] - Alimento não encontrado!\n')					
		case 2:
			clear_console()
			imc_data = calc_imc(user['weight'], user['height'])
					
			print(f'\n{user['name']} seu IMC é {imc_data[0]:.2f} e sua classificação é {imc_data[1]}\n')
	
			option_selected = int(input(f'1 - Voltar ao menu\n2 - Sair\n'))
			user_menu(user) if option_selected == 1 else user_logout(user)
		case 3:
			clear_console()
			protein = calc_protein(user['weight'], user['objective'])
			print(f'Você deve consumir {protein}g de proteínas diárias para alcaçar seu objetivo de {"hipertrofia 💪" if user["objective"] == 1 else "emagrecer 🫢"}\n')
   
			option_selected = int(input(f'1 - Voltar ao menu\n2 - Sair\n'))
			user_menu(user) if option_selected == 1 else user_logout(user)   		
		case 4:
			clear_console()
			print('Digite os novos valores para:\n')
			new_height = float(input('Altura: ').replace("," , "."))
			new_weight = float(input('Peso: ').replace("," , "."))
			new_objective = int(input('Objetivo:\n1 - Hipertrofia\n2 - Emagrecer\n'))
   
			new_data = [new_height, new_weight, new_objective, user['id']]	
			edited = edit_user(new_data)
			if edited:
				clear_console()
				print('Dados atualizados com sucesso')
    
				option_selected = int(input(f'\n\n1 - Voltar ao menu\n2 - Sair\n'))
				user_menu(user) if option_selected == 1 else user_logout(user)
			else:
				print('[!ERRO] - Não foi possivel atualizar os dados\n\n')
				
				option_selected = int(input(f'\n\n1 - Voltar ao menu\n2 - Sair\n'))
				user_menu(user) if option_selected == 1 else user_logout(user)
		case 5:
			clear_console()		
			confirm = int(input('Tem certeza disso? Esta ação não pode ser desfeita:\n\n1 - Sim\n2 - Não\n'))
			if confirm == 1:
				deleted = delete_user(user['id'])
   
				if deleted:
					clear_console()
					print('Sua conta foi excluida com sucesso, mas crie outra quando quiser 😇\n\n')

					option_selected = int(input(f'\n\n1 - Menu principal\n'))
					if option_selected == 1:
						from main import main
						main()
					else:
						print('Opção inválida')
						return None
				else:
					print('[!ERRO] - Não foi possível excluir sua conta no momento, tente mais tarde')

					option_selected = int(input(f'\n\n1 - Voltar ao menu\n2 - Sair\n'))
					user_menu(user) if option_selected == 1 else user_logout(user)
			else:
				clear_console()
				print('Ufa... pensamos que perderiamos você 😰')

				option_selected = int(input(f'\n\n1 - Voltar ao menu\n2 - Sair\n'))
				user_menu(user) if option_selected == 1 else user_logout(user)	
		case 6:
			user_logout(user)
		case _:
			clear_console()
			print('[!ERRO] - Opção inválida!')
			user_menu(user)
