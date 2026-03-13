# Sistema Bancário Python

Sistema bancário simples em Python, desenvolvido em **modo console**, utilizando **Programação Orientada a Objetos (POO)**.

## Funcionalidades
- Criar clientes e contas (Corrente e Poupança)
- Depósitos e saques (com limite na corrente)
- Extrato e histórico de transações
- Aplicar rendimento na poupança
- Menu interativo completo

## Conceitos de POO utilizados
- **Classes**: Cliente, Agencia, Conta, ContaCorrente, ContaPoupanca
- **Herança**: ContaCorrente e ContaPoupanca herdam de Conta
- **Polimorfismo**: Método `sacar()` com regras diferentes por tipo de conta
- **Abstração**: Conta como classe abstrata

## Como usar
1. Salve o arquivo `sistema_bancario.py`
2. Execute: `python sistema_bancario.py`
3. Siga o menu interativo

## Como executar
```bash
python sistema_bancario.py
