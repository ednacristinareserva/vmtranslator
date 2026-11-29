# VMTranslator — Tradutor VM para Assembly Hack

## 1. Sobre o projeto

O VMTranslator é um tradutor desenvolvido em Python que converte comandos da linguagem intermediária VM (Virtual Machine) para código Assembly Hack, conforme a arquitetura e as especificações do projeto Nand2Tetris.

O projeto contempla as funcionalidades das Partes 1 e 2, incluindo operações aritméticas, acesso à memória, controle de fluxo e chamadas de funções.

## 2. Integrantes

- **Discente:** Edna Cristina Durans Santos — Matrícula: 20260038268
- **Discente:** Cleila Monteiro Dutra Galiz — Matrícula: 2023027500

## 3. Tecnologias utilizadas

- Linguagem: Python 3
- Paradigma: Programação modular
- Ambiente de desenvolvimento: Visual Studio Code
- Arquitetura de destino: Hack (Nand2Tetris)

## 4. Estrutura do projeto

```text
vmtranslator/
├── parser/
│   ├── __init__.py
│   └── parser.py
├── codewriter/
│   ├── __init__.py
│   └── codewriter.py
├── main/
│   ├── __init__.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   ├── test_parser.py
│   └── test_codewriter.py
├── examples/
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Funcionalidades implementadas

### Parte 1 — Acesso à memória e operações aritméticas

- Operações aritméticas: `add`, `sub` e `neg`.
- Operações lógicas: `eq`, `gt`, `lt`, `and`, `or` e `not`.
- Comandos `push` e `pop`.
- Segmentos de memória: `constant`, `local`, `argument`, `this`, `that`, `temp`, `pointer` e `static`.

### Parte 2 — Controle de fluxo e funções

- Comandos `label`, `goto` e `if-goto`.
- Declaração de funções com `function`.
- Chamadas de funções com `call`.
- Retorno de funções com `return`.
- Inicialização da pilha (bootstrap), com configuração de SP para 256 e chamada de `Sys.init` quando existe `Sys.vm` no diretório.
- Tradução de múltiplos arquivos `.vm` em um único arquivo `.asm`.

## 6. Como executar

É necessário ter o Python 3 instalado.

Execute os comandos na raiz do projeto.

### Traduzir um arquivo VM

```powershell
py -m main.main examples/SimpleAdd.vm
```

O arquivo Assembly será gerado no mesmo diretório do arquivo `.vm`.

### Traduzir um diretório

```powershell
py -m main.main examples/TesteDiretorio
```

O tradutor processará os arquivos `.vm` do diretório em ordem alfabética e gerará um único arquivo `.asm` dentro da própria pasta.

## 7. Executar os testes automatizados

Para executar a suíte de testes:

```powershell
py -m unittest discover -s tests -v
```

Os testes verificam o funcionamento do parser e do codewriter.

**Resultado atual: 27 testes automatizados aprovados.**

## 8. Validação

A implementação foi validada por meio de testes automatizados e execução de exemplos no CPU Emulator do Nand2Tetris.

Foram verificados:

- Tradução e execução de operações aritméticas, com o exemplo `SimpleAdd`.
- Operações de comparação (`eq`, `gt` e `lt`), incluindo valores negativos.
- Chamadas e retornos de funções (`function`, `call` e `return`), com resultado de soma igual a 15.
- Geração de arquivo Assembly a partir de múltiplos arquivos VM em um diretório.

Os arquivos Assembly gerados podem ser avaliados utilizando as ferramentas oficiais do Nand2Tetris, como o CPU Emulator.

## 9. Controle de versão

O projeto utiliza Git e GitHub para controle de versão.

A tag `parte1` identifica a conclusão da primeira etapa do projeto.

## 10. Repositório

[VMTranslator — GitHub](https://github.com/ednacristinareserva/vmtranslator)

## 11. Referências

- [Nand2Tetris — The Elements of Computing Systems](https://www.nand2tetris.org/)
- [Nand2Tetris — Software Suite](https://www.nand2tetris.org/software)
