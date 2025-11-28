# app/config.py
import os

DB_CONFIG = {
    "user": "******",                     # Ex: Usuario
    "password": "**********",             # A senha real
    "host": "***.***.*.*",                # O IP do servidor
    "port": "1521",                       # Porta padrão
    "service_name": "****",               # O nome do serviço (SID)
    "client_path": None 
}

# Clientes Alvo para o Update
CLIENTES_ALVO = (7607, 7609)

# Regras de Negócio
REGRAS_CUSTO = {
    "Filial 2 - Porto Velho": "C",
    "Filial 24 - Guajará-Mirim": "V"
}

# Textos da Aplicação
APP_TITLE = "Gerenciador de Custos de Transferência - DisdalTECH"
APP_FOOTER = "Desenvolvido por DisdalTECH v_1.00"
APP_SLOGAN = "2025 - Todos os direitos reservados"