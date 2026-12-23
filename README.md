# BugHunter-Alvo-Python-Pagamentos

> ⚠️ **PROJETO COM BUGS PLANTADOS DE PROPÓSITO — NÃO USAR EM PRODUÇÃO.**
> Este repositório é um alvo de análise do **BugHunter**, ferramenta de
> revisão de código com IA. Os problemas aqui dentro foram plantados
> deliberadamente para a ferramenta encontrar, classificar e sugerir
> correção. Não copie este código para sistemas reais.

## O que é

Projeto pequeno em Python 3 simulando transferências entre contas fictícias. Ele roda, tem
testes do caminho feliz passando e contém cerca de **10 problemas
plantados** de famílias variadas, realistas dentro do tema, para o
BugHunter caçar e para o eval da ferramenta medir acerto contra
falso positivo com gabarito conhecido fora deste repositório.

## Famílias de problemas plantados

Sem entregar o gabarito linha a linha, os problemas moram nestas
famílias:

- tipo numérico para dinheiro
- transação e rollback
- idempotência
- saldo e limites
- auditoria
- validação de valor e de contas
- privacidade do extrato
- cálculo de taxa

## Como rodar

Pré-requisito: Python 3.10 ou mais novo, gratuito.

```bash
python3 src/__main__.py
```

Saída esperada: demonstração curta com valores fictícios impressos
no console, sem erro.

## Como testar

```bash
python3 -m unittest discover -s tests -v
```

Os testes cobrem apenas o caminho feliz e devem passar. Eles não
revelam o gabarito completo dos problemas plantados de propósito:
quem deve encontrar os problemas é o BugHunter.

## Estrutura

```text
src/pagamentos.py, src/__main__.py, tests/test_pagamentos.py
README.md
.gitignore
```

Código etiquetado por regra do projeto: descritivo detalhado antes
de cada classe ou tipo e uma linha acima de cada método ou função
resumindo o que ele faz.

## Reset para o estado original com bugs

Depois que correções forem aplicadas neste alvo, dá para restaurar
o estado original com todos os bugs plantados:

1. Baixe o arquivo `BugHunter-Alvo-Python-Pagamentos-original.zip` da **Release** deste
   repositório no GitHub.
2. Apague o conteúdo atual da pasta do projeto e extraia o zip no
   lugar.
3. Rode os testes para confirmar que voltou ao estado original.

O zip é a foto do commit inicial limpo deste repositório e não faz
parte do código analisado pelo BugHunter.

## Aviso final

Nenhum dado real, nenhum segredo real: nomes, contas, senhas e
chaves aqui dentro são fictícios e óbvios. Se você chegou aqui sem
conhecer o BugHunter, trate este repositório como material de
estudo de revisão de código, nunca como referência de implementação.
