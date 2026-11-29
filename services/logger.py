"""
Registro (log) das instalações.

Tudo que acontece durante uma instalação, incluindo o que o apt, os downloads
e os scripts imprimem, é gravado em um arquivo de texto. Assim o usuário vê
o que aconteceu sem precisar de um terminal.
"""
import os
import subprocess
from datetime import datetime

# Pasta padrão do Linux para logs de programas do usuário: ~/.local/state
LOG_DIR = os.path.join(os.path.expanduser("~"), ".local", "state", "tuxbuilder")
LOG_PATH = os.path.join(LOG_DIR, "tuxbuilder.log")


def start_log():
    """
    Começa um log novo, apagando o da instalação anterior.
    Assim o arquivo sempre mostra só a última instalação.
    """
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(LOG_PATH, "w", encoding="utf-8") as file:
        file.write(f"TuxBuilder - instalação iniciada em {datetime.now():%d/%m/%Y %H:%M:%S}\n\n")


def log(message):
    """
    Escreve uma linha no log, com o horário na frente.
    Exemplo: [14:32:05] Baixando Google Chrome...
    """
    with open(LOG_PATH, "a", encoding="utf-8") as file:
        file.write(f"[{datetime.now():%H:%M:%S}] {message}\n")


def run_and_log(command):
    """
    Roda um comando e grava no log tudo que ele imprimir, inclusive os erros.
    Se o comando falhar, levanta subprocess.CalledProcessError
    (igual ao subprocess.run com check=True).
    """
    log("Executando: " + " ".join(command))
    with open(LOG_PATH, "a", encoding="utf-8") as file:
        # stdout=file manda a saída para o arquivo; stderr=STDOUT junta os erros nela
        subprocess.run(command, stdout=file, stderr=subprocess.STDOUT, check=True)


def open_log():
    """
    Abre o log no editor de texto padrão do sistema.
    """
    subprocess.Popen(["xdg-open", LOG_PATH])
