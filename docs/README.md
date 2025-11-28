# DisdalCustoUpdater v1.0 (Versão Legacy 32-bit)

Ferramenta corporativa para padronização de custos de transferência entre filiais no ERP Winthor.

## 📋 Contexto Técnico
Esta aplicação foi desenvolvida especificamente em **arquitetura 32-bits (x86)** para garantir compatibilidade com o Oracle Client legado instalado no servidor de produção da Disdal.

**Atenção:** Não tente compilar este projeto usando um Python 64-bits, pois resultará no erro `DPI-1047` (incompatibilidade de arquitetura DLL).

## 🛠 Tecnologias
- **Linguagem:** Python 3.8.6 (32-bit)
- **Interface:** Tkinter (Nativo)
- **Banco de Dados:** cx_Oracle (Oracle Client 11g/12c - 32bit)
- **Compilação:** PyInstaller (OneFile)

## ⚙️ Configuração do Ambiente de Desenvolvimento
Para dar manutenção neste projeto, você **não** deve usar o Python padrão da sua máquina se ele for 64-bits.

1. **Instalação do Python:**
   Certifique-se de ter o Python 3.8 (x86/32-bit) instalado em uma pasta separada (ex: `C:\Python38_32`).

2. **Ambiente Virtual:**
   Ative o ambiente virtual específico criado no projeto:
   `.\venv32\Scripts\activate`

3. **Dependências:**
   `pip install cx_Oracle Pillow pyinstaller`

## 🚀 Como Compilar (Gerar novo .exe)
Para gerar o executável final compatível com o servidor:

1. Ative o venv 32-bits.
2. Limpe as pastas `dist` e `build` antigas.
3. Execute o comando:
   ```powershell
   pyinstaller --noconsole --onefile --windowed --name="DisdalCustoUpdater_x86" --icon="assets/logo.ico" --add-data "assets/logo.png;assets" main.py