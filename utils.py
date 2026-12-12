import subprocess    # IMPORT PARA LIMPAR CONSOLE
import os            # IMPORT PARA LIMPAR CONSOL


# FUNÇÃO QUE LIMPA O CONSOLE
def clear_console() -> None:
    if os.name == 'nt':
        subprocess.run('cls', shell=True)
    else:
        subprocess.run('clear', shell=True)
