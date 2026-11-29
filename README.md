# TuxBuilder 🐧🔧

**Instalador gráfico de aplicativos para sistemas Debian/Ubuntu**

[![Licença: GPL v3](https://img.shields.io/badge/Licen%C3%A7a-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/)
[![Plataforma: Linux](https://img.shields.io/badge/plataforma-Linux-lightgrey.svg)](https://debian.org)

Escolha os aplicativos que quer em uma janela, clique em **Instalar** e o TuxBuilder cuida do resto.

## ✨ Funcionalidades

- ✅ Instalação de vários aplicativos de uma vez
- ✅ Aplicativos organizados por categoria
- ✅ Três formas de instalação: pacotes do APT, arquivos `.deb` oficiais e scripts de instalação
- ✅ Pede a senha de administrador por uma janela gráfica (pkexec), sem precisar de terminal
- ✅ Funciona no Debian, Ubuntu e derivados (Linux Mint, Zorin OS, Pop!_OS...)

## 📂 Categorias

| Categoria | Exemplos |
|---|---|
| Web | Firefox, Google Chrome, Brave, Discord, Thunderbird |
| Programação | Git, Visual Studio Code, Docker, Node.js, Python pip |
| Escritório | LibreOffice, Calibre, Okular, KeePassXC |
| Multimídia | VLC, GIMP, OBS Studio, Kdenlive, Blender |
| Sistema | Htop, Timeshift, GParted, Synaptic, Flatpak |

## 📦 Requisitos

- Sistema operacional baseado em Debian/Ubuntu
- Python 3.6 ou superior
- Tkinter (geralmente já vem instalado; se não, `sudo apt install python3-tk`)
- `curl` e `pkexec` (o programa avisa se algum deles estiver faltando)
- Senha de administrador para instalar os aplicativos

## 🚀 Como usar

### Pelo pacote .deb (recomendado)

Baixe o arquivo `.deb` da versão mais recente na página de [Releases](https://github.com/DanuelDev/TuxBuilder/releases) e instale:

```bash
sudo apt install ./tuxbuilder_1.0.0_all.deb
```

Também dá para instalar com dois cliques no arquivo. O apt instala sozinho o que estiver faltando (Python, Tkinter, `curl` e `pkexec`). Depois, abra o **TuxBuilder** pelo menu de aplicativos ou rode `tuxbuilder` no terminal.

> Se instalar com `sudo dpkg -i`, as dependências não são instaladas automaticamente. Nesse caso, rode `sudo apt install -f` em seguida.

Para desinstalar: `sudo apt remove tuxbuilder`

### Log da instalação

Tudo que acontece durante a instalação (downloads, saída do apt e dos scripts) é gravado em `~/.local/state/tuxbuilder/tuxbuilder.log`. Ao terminar, o TuxBuilder pergunta se você quer abrir o log. O arquivo guarda só a última instalação.

### Pelo código-fonte

```bash
# Clone o repositório
git clone https://github.com/DanuelDev/TuxBuilder.git
cd TuxBuilder

# Atualize o sistema antes (recomendado)
sudo apt update && sudo apt upgrade

# Rode o programa
python3 main.py
```

## 🗂️ Estrutura do projeto

```
TuxBuilder/
├── main.py                  # Ponto de entrada: verifica o sistema e abre o menu
├── data/                    # Catálogos de aplicativos (um JSON por categoria)
├── services/
│   ├── catalog_loader.py    # Lista de categorias e leitura dos catálogos
│   ├── installer.py         # Download e instalação dos aplicativos
│   └── logger.py            # Log das instalações
├── system/
│   └── dependencies.py      # Verifica se o sistema tem o que o programa precisa
├── ui/
│   ├── menu.py              # Janela principal com os botões de categoria
│   └── category_view.py     # Janela com a lista de aplicativos de uma categoria
└── assets/
    ├── icon.png             # Ícone do TuxBuilder em png
    └── icon.svg             # Ícone do TuxBuilder em svg
```

## ➕ Como adicionar um aplicativo

Abra o JSON da categoria em `data/` e adicione uma entrada. Existem três formatos:

```json
{
    "VLC": {
        "method": "apt",
        "package": "vlc"
    },
    "Google Chrome": {
        "method": "deb",
        "url": "https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb"
    },
    "Brave": {
        "method": "script",
        "url": "https://dl.brave.com/install.sh"
    }
}
```

- **`apt`**: instala um pacote dos repositórios do sistema. Antes de adicionar, confira se o pacote existe com `apt-cache policy nome-do-pacote`. Se um pacote não existir, a instalação de todos os apps selecionados junto com ele falha.
- **`deb`**: baixa um arquivo `.deb` do site oficial e instala com o APT. Use para apps que não estão nos repositórios.
- **`script`**: baixa um script de instalação oficial e o executa como administrador. Use só com scripts de fontes confiáveis.

## ➕ Como adicionar uma categoria

1. Crie o arquivo do catálogo em `data/`, por exemplo `data/games.json`.
2. Adicione uma linha em `CATEGORIES`, no arquivo `services/catalog_loader.py`:

```python
"Jogos": os.path.join(DATA_DIR, "games.json"),
```

O botão aparece no menu automaticamente.

## 📄 Licença

Distribuído sob a licença GNU GPL v3. Veja o arquivo [LICENSE](LICENSE).
