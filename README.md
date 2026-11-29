# Sistema de Monitoramento Bacteriano

## Descrição do projeto

Este projeto consiste no desenvolvimento de um sistema em Python para o monitoramento sazonal de bactérias associadas a infecções em pacientes internados em Unidades de Terapia Intensiva (UTI).

O sistema permite registrar e consultar informações sobre bactérias, datas de registro e setores hospitalares, utilizando um arquivo CSV para armazenamento dos dados.

## Funcionalidades

1. Cadastro de bactérias.
2. Consulta dos registros cadastrados.
3. Busca de bactérias por nome utilizando busca sequencial.
4. Ordenação dos registros pelo código utilizando o método de ordenação por inserção.
5. Encerramento do sistema.
6. Busca de registros por código utilizando busca binária.

## Tecnologias utilizadas

- Python
- Arquivos CSV
- Visual Studio Code

## Organização dos arquivos

- `sistema.py`: arquivo principal do sistema.
- `port_csv.py`: responsável pela leitura e gravação dos registros.
- `busca_ordenacao.py`: contém os algoritmos de busca e ordenação.
- `bacterias.csv`: arquivo utilizado para armazenar os registros.

## Como executar o projeto

1. Instale o Python.
2. Baixe ou clone este repositório.
3. Abra a pasta do projeto no Visual Studio Code.
4. Execute o arquivo `sistema.py` pelo terminal:

```bash
python sistema.py
```

## Objetivo acadêmico

O projeto foi desenvolvido como atividade acadêmica do curso de Análise e Desenvolvimento de Sistemas, com o objetivo de aplicar conceitos de programação em Python, manipulação de arquivos, estruturas de dados, busca e ordenação.
