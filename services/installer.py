"""
Funções que instalam os aplicativos no sistema.

As instalações rodam como administrador através do pkexec, que abre
uma janela pedindo a senha do usuário. Os downloads rodam como usuário comum.
Tudo o que acontece é gravado no log (veja services/logger.py).
"""
import os
import subprocess
import tempfile

from services.logger import log, run_and_log, start_log

# Caminhos completos dos programas usados (evita depender do PATH)
PKEXEC = "/usr/bin/pkexec"
APT = "/usr/bin/apt"
CURL = "/usr/bin/curl"
SH = "/bin/sh"
ENV = "/usr/bin/env"


def download(url, extension):
    """
    Baixa um arquivo para a pasta temporária e devolve o caminho dele.
    Exemplo: download("https://.../chrome.deb", ".deb") -> "/tmp/tmpab12cd.deb"
    """
    file_descriptor, path = tempfile.mkstemp(suffix=extension)
    os.close(file_descriptor)
    os.chmod(path, 0o644)  # permite que o apt (usuário _apt) leia o arquivo

    try:
        run_and_log([CURL, "-fsSL", "-o", path, url])
    except subprocess.CalledProcessError:
        os.remove(path)  # não deixa arquivo pela metade na pasta temporária
        raise

    return path


def install_apps(apps):
    """
    Instala os aplicativos recebidos.

    Recebe um dicionário {nome: entrada do catálogo}, por exemplo:
        {"VLC": {"method": "apt", "package": "vlc"}}

    Devolve uma lista com as mensagens de erro (vazia se deu tudo certo).
    """
    start_log()
    log("Aplicativos selecionados: " + ", ".join(apps))

    errors = []
    downloaded_files = []  # arquivos temporários, apagados no final

    apt_items = []  # nomes de pacotes e arquivos .deb, instalados juntos pelo apt
    apt_names = []  # nomes dos apps que vão pelo apt (para a mensagem de erro)
    scripts = []    # lista de (nome do app, caminho do script)

    try:
        # Passo 1: separar os apps pelo método e baixar o que precisar
        for name, app in apps.items():
            try:
                if app["method"] == "apt":
                    apt_items.append(app["package"])
                    apt_names.append(name)

                elif app["method"] == "deb":
                    log(f"Baixando {name}...")
                    path = download(app["url"], ".deb")
                    downloaded_files.append(path)
                    apt_items.append(path)  # o apt também instala arquivos .deb
                    apt_names.append(name)

                elif app["method"] == "script":
                    log(f"Baixando o script de instalação do {name}...")
                    path = download(app["url"], ".sh")
                    downloaded_files.append(path)
                    scripts.append((name, path))

            except subprocess.CalledProcessError:
                log(f"ERRO: falha no download do {name}")
                errors.append(f"{name}: falha no download")

        # Passo 2: instalar tudo que vai pelo apt de uma vez (pede a senha uma vez só).
        # Sem terminal, ninguém responde às perguntas que alguns pacotes fazem;
        # DEBIAN_FRONTEND=noninteractive faz o apt usar a resposta padrão.
        if apt_items:
            log("Instalando com o apt: " + ", ".join(apt_names))
            try:
                run_and_log([PKEXEC, ENV, "DEBIAN_FRONTEND=noninteractive",
                             APT, "install", "-y"] + apt_items)
            except subprocess.CalledProcessError:
                log("ERRO: o apt falhou")
                errors.append("Falha no apt ao instalar: " + ", ".join(apt_names))

        # Passo 3: rodar os scripts de instalação, um por um
        for name, path in scripts:
            log(f"Rodando o script de instalação do {name}...")
            try:
                run_and_log([PKEXEC, SH, path])
            except subprocess.CalledProcessError:
                log(f"ERRO: o script de instalação do {name} falhou")
                errors.append(f"{name}: o script de instalação falhou")

    finally:
        # Passo 4: apagar os arquivos baixados, mesmo se algo deu errado
        for path in downloaded_files:
            os.remove(path)

    if errors:
        log(f"Instalação concluída com {len(errors)} erro(s).")
    else:
        log("Instalação concluída com sucesso!")

    return errors
