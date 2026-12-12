import mysql.connector
from mysql.connector import Error

from database import *
from menus import *

import csv
import os


ARQUIVO = "users.csv"
CAMPOS = ["name", "email", "password", "height", "weight", "objective"]


# CREATE - FUNÇÃO REGISTRA OS DADOS DO USUÁRIO NO AQUIVO CSV
def register_user_csv(user: dict) -> None:
  file_exists = os.path.exists(ARQUIVO)

  with open(ARQUIVO, "a", newline="", encoding="utf-8") as file:
      writer = csv.DictWriter(file, fieldnames=CAMPOS)

      if not file_exists:
          writer.writeheader()
      writer.writerow(user) 
  
  
# READ - FUNÇÃO QUE VERIFICA SE O USUÁRIO ESTA CADASTRADO, SE ESTIVER RETORNA UM DICIONÁRIO COM OS DADOS DO USER
def login(credentials) -> dict | None:
  email, senha = credentials  
  cursor = None
  
  connection = handle_connect()
  if connection is None:
    return None  
  
  sql = '''SELECT * FROM TTFIT_users WHERE email = %s AND password = %s'''
  
  try:
    cursor = connection.cursor(dictionary=True)
    cursor.execute( sql, (email, senha) )
    return cursor.fetchone()  
  except Error as erro:
    print(f'[!ERRO AO LOCALIZAR USUÁRIO] - {erro}')
    return None  
  finally:
    if cursor is not None:
      cursor.close()
    connection.close()
 

# UPDATE - FUNÇÃO QUE EDITA INFORMAÇÕES DO USUÁRIO APÓS O LOGIN
def edit_user(values: list) -> bool | None:
  connection = handle_connect()
  if connection is None:
    return None
  
  cursor = None
  sql = '''UPDATE TTFIT_users SET height = %s, weight = %s, objective = %s WHERE id = %s'''
  
  try:
    cursor = connection.cursor()
    cursor.execute(sql, values)
    connection.commit()
    return True
  except Error as erro:
    print(f'{erro}')
  finally:
    if cursor is not None:
      cursor.close()
    connection.close()

 
# DELETE - FUNÇÃO QUE DELETE O USER DO MYSQL PELO ID 
def delete_user(id: int) -> bool:
  connection = handle_connect()
  if connection is None:
    return False
  
  cursor = None
  sql = '''DELETE FROM TTFIT_users WHERE id = %s'''
    
  try:
    cursor = connection.cursor()
    cursor.execute(sql, (id, ))
    connection.commit()
    return True
  except Error as erro:
    print(f'[!ERRO] - Não foi possivel o usuário - {erro}')
    return False
  finally:
    if cursor is not None:
      cursor.close()
      connection.close()