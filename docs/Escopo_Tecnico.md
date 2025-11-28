# Escopo do Projeto: Atualizador de Custos (DisdalCustoUpdater)

## 1. Objetivo
Criar uma solução "One-Click" integrada ao ambiente Winthor para alterar o parâmetro de custo de transferência (`TIPOCUSTOTRANSF`) baseado na filial de origem selecionada pelo usuário.

## 2. Regras de Negócio
- **Tabela Afetada:** PCCLIENT (Oracle)
- **Campo Atualizado:** TIPOCUSTOTRANSF
- **Filtro (Target):** Apenas clientes códigos **7607** e **7609**.
- **Mapeamento:**
    - Filial 2 Rondônia -> C
    - Filial 24 Guajará- -> CUSTO_REPOSICAO
    - Filial 3 (Norte)  -> CUSTO_ULT_ENTRADA
    - Outros -> CUSTO_PADRAO

## 3. Requisitos de Infraestrutura (Crítico)
- O software deve rodar em servidores legados com arquitetura **Windows 32-bits**.
- Dependência estrita do **Oracle Instant Client 32-bits**.

## 4. Entregável
- Um único arquivo executável (`DisdalCustoUpdater_x86.exe`) contendo todas as dependências, imagens e configurações, pronto para ser copiado para qualquer pasta do servidor sem instalação prévia.

---
**Status:** Concluído e Homologado.