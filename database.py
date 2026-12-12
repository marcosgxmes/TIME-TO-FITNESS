import mysql.connector
from mysql.connector import Error

import os
from dotenv import load_dotenv 


# CARREGA AS VARIAVEIS DE AMBIENTE
load_dotenv()


# FUNÇÃO QUE REALIZA CONEXÃO COM DATABASE DO MYSQL
def handle_connect():
  try:
    connection = mysql.connector.connect (
      host     = os.getenv("DB_HOST"),
      user     = os.getenv("DB_USER"),
      password = os.getenv("DB_PASSWORD"),
      database = os.getenv("DB_NAME")
    )        
    if connection.is_connected(): return connection
  except Error as erro:
    print(f'[!ERRO DE CONEXÃO] - Não foi possível realizar a conexão ao MySQL!\n {erro}')
    return None
   

# FUNÇÃO QUE CRIA DUAS TABELAS NO MYSQL, USERS E FOODS, NA ENTIDADE FOODS TAMBÉM É REALIZADA A CARGA DE ALGUNS REGISTROS 
def create_tables():
  connection = handle_connect()
  if connection is None:
    return None  
   
   # CRIAÇÃO DA ENTIDADE USERS
  sql = '''
    CREATE TABLE IF NOT EXISTS TTFIT_users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(150) NOT NULL,
        email VARCHAR(150) NOT NULL UNIQUE,
        password VARCHAR(20) NOT NULL,
        height DECIMAL(3,2) NOT NULL,
        weight DECIMAL(3,1) NOT NULL,
        objective INT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP        
    );
  '''   
  cursor = None
  
  try:
      cursor = connection.cursor()
      cursor.execute(sql)
      connection.commit()
      print('Tabela users criada com sucesso')
  except Error as erro:
      print(f'[!ERRO] - Não foi possivel criar a tabela useus - {erro}')
  
  
  
  # CARGA DE DADOS DOS ALIMENTOS
  foods_values = [
    ('arroz branco cozido', 128),
    ('feijão carioca cozido', 76),
    ('pão francês', 300),
    ('café com açúcar', 34),
    ('carne bovina grelhada', 250),
    ('frango grelhado', 165),
    ('ovo cozido', 146),
    ('leite integral', 61),
    ('macarrão cozido', 102),
    ('batata inglesa cozida', 52),
    ('mandioca cozida', 125),
    ('banana prata', 98),
    ('laranja', 46),
    ('maçã', 56),
    ('tomate', 15),
    ('alface', 11),
    ('cenoura cozida', 30),
    ('queijo mussarela', 330),
    ('farinha de mandioca', 361),
    ('açúcar refinado', 387),
  ]
    
    
  # CRIAÇÃO DA ENTIDADE FOOD E ALIMENTAÇÃO DOS REGISTORS
  sql = '''
    CREATE TABLE IF NOT EXISTS TTFIT_foods (
      id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(150) NOT NULL UNIQUE,
      calories INT NOT NULL     
    );
    
    INSERT INTO TTFIT_foods (name, calories)
      VALUES (%s, %s);
  ''' 

  try:
    cursor = connection.cursor()
    cursor.executemany(sql, foods_values)
    connection.commit()
    print('Tabela foods e cargas feitas com sucesso')
  except Error as erro:
    print(f'[!ERRO] - Não foi possivel realizar a carga de dados no Mysql - {erro}')
  finally:
    if cursor is not None:
      cursor.close
    connection.close()

#create_tables()
