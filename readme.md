- **Registro e Busca de Veículos — Oficina Mecânica**

CLI em Python (biblioteca padrão, terminal) para cadastro e consulta de veículos em memória utilizando `list` e `dict`, laços `for`/`while True`, condicionais e normalização de strings (`strip`/`lower`).

## Funcionalidades

- **Cadastro em lote:** Registra marca, modelo, ano, dono e código do cliente.
- **Busca interativa:** Consulta veículos cadastrados por código do cliente, dono, modelo ou ano.
- **Normalização de dados:** Padroniza entradas textuais em letras minúsculas e remove espaços extras.

## Como executar

1. Certifique-se de ter o **Python 3** instalado.
2. Baixe ou clone este repositório.
3. No terminal, navegue até a pasta do projeto e execute:

```bash
python nome_do_arquivo.py
```

## Tecnologias e recursos utilizados

- **Linguagem:** Python 3 (apenas biblioteca padrão, sem dependências externas)
- **Estruturas de dados:** `list` e `dict`
- **Controle de fluxo:** `for`, `while True`, `if/else`, `continue`, `break` e `for...else`
- **Manipulação e tipagem:** `input()`, `print()`, `range()`, `int()`, `str()`, `.strip()` e `.lower()`

## Observações

- Os registros são mantidos apenas em memória durante a execução do script.
- A busca retorna a primeira ocorrência correspondente encontrada na lista.