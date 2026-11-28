"""
Leitura dos catálogos de aplicativos (arquivos JSON da pasta data/).
"""
import json
import os

# Pasta "data" do projeto. Usamos o caminho completo para o programa
# funcionar mesmo quando é executado a partir de outra pasta.
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_DIR, "data")

# Categorias exibidas no menu: texto do botão -> arquivo do catálogo.
# Para criar uma categoria nova, adicione uma linha aqui e crie o JSON em data/.
CATEGORIES = {
    "Web": os.path.join(DATA_DIR, "web.json"),
    "Programação": os.path.join(DATA_DIR, "development.json"),
    "Escritório": os.path.join(DATA_DIR, "office.json"),
    "Multimídia": os.path.join(DATA_DIR, "multimedia.json"),
    "Sistema": os.path.join(DATA_DIR, "system.json"),
}

# Métodos de instalação aceitos -> campo obrigatório de cada um
#   "VLC":    {"method": "apt",    "package": "vlc"}
#   "Chrome": {"method": "deb",    "url": "https://.../chrome.deb"}
#   "Brave":  {"method": "script", "url": "https://.../install.sh"}
REQUIRED_FIELD = {
    "apt": "package",
    "deb": "url",
    "script": "url",
}


def load_catalog(catalog_path):
    """
    Lê um catálogo JSON e devolve um dicionário {nome do app: entrada}.
    Dá erro se alguma entrada estiver mal escrita, para o problema
    aparecer logo ao abrir a categoria e não só na hora de instalar.
    """
    with open(catalog_path, "r", encoding="utf-8") as file:
        apps = json.load(file)

    for name, app in apps.items():
        method = app.get("method")

        if method not in REQUIRED_FIELD:
            raise ValueError(f"'{name}': método de instalação desconhecido: {method}")

        field = REQUIRED_FIELD[method]
        if not app.get(field):
            raise ValueError(f"'{name}': falta o campo '{field}' (obrigatório para o método '{method}')")

    return apps
