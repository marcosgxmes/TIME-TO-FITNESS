import csv
from database import *


# FUNÇÃO QUE ENVIA O NOVO USER CADASTRADO DO CSV PARA O MYSQL
def upload_users_csv(path: str = 'users.csv') -> bool:
  try:
    with open(path, encoding='utf-8-sig', newline='') as file:
      rows = list(csv.DictReader(file))
  except FileNotFoundError:
    print(f'[!ERRO] - Arquivo {path} não encontrado.')
    return False

  if not rows:
    print('[!] O arquivo não tem dados para importar.')
    return False

  try:
    row = rows[-1] 
    values = (
      row['name'].strip(),
      row['email'].strip(),
      row['password'],
      float(row['height']),
      float(row['weight']),
      int(row['objective'].strip()),
    )
  except (KeyError, ValueError) as erro:
    print(f'[!ERRO] - CSV inválido (coluna ausente ou valor fora do formato) - {erro}')
    return False

  connection = handle_connect()
  if connection is None:
    return False

  cursor = None
  sql = '''INSERT INTO TTFIT_users (name, email, password, height, weight, objective)
           VALUES (%s, %s, %s, %s, %s, %s)'''

  try:
    cursor = connection.cursor()
    cursor.execute(sql, values)
    connection.commit()
    print(f'[OK] Usuário {values[0]} importado.')
    return True
  except Error as erro:
    connection.rollback()
    print(f'[!ERRO AO IMPORTAR USUÁRIO] - {erro}')
    return False
  finally:
    if cursor is not None:
      cursor.close()
    connection.close()
    