from mysql.connector import Error
from database import handle_connect


# FUNÇÃO QUE EXIBE AS CALORIAS POR PORÇÃO DE 100G, DOS 20 ALIMENTOS MAIS CONSUMIDOS NO BRASIL
def calc_calories() -> list[dict]:
    connection = handle_connect()    
    if connection is None:
        return []
    
    cursor = None    
    sql = '''SELECT name, calories FROM TTFIT_foods'''
    
    try:
        cursor = connection.cursor()
        cursor.execute(sql)
        return cursor.fetchall()
    except Error as erro:
        print(f'[!ERRO] - Não foi possivel listar os alimentos - {erro}')
        return []
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


# FUNÇÃO PARA CALCULAR O IMC DO USUÁRIO
def calc_imc(weight: float, height: float) -> tuple:
    imc_class = ""
    imc = weight / (height ** 2)
    
    if imc < 18.5: imc_class = "abaixo do peso 😥"
    if imc > 18.5 < 25: imc_class = "peso normal 👌"
    if imc > 24.9 < 30: imc_class = "excesso de peso 😥"
    if imc > 29.9 < 35 : imc_class = "besidade classe I 🫢"
    if imc > 34.9 < 40: imc_class = "besidade classe II 🫢"
    if imc > 40: imc_class = "besidade classe III 🫢"
        
    return (imc, imc_class)
 

# FUNÇÃO QUE VERIFICA A QUANTIDADE DE PROTEÍNA DIÁRIA NECESSÁRIA
def calc_protein(weight: float, objective: int) -> float:
    weight = float(weight)
    return weight * 1.9 if objective == 1 else weight * 1.4