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

A validação utiliza os 11 testes oficiais dos Projects 07 e 08 do Nand2Tetris, executados no CPU Emulator. O resultado esperado de cada teste é a mensagem `Comparison ended successfully`.

### Parte 1 — Project 07

| Teste | Funcionalidade | Resultado |
| --- | --- | --- |
| SimpleAdd | Soma e empilhamento de constantes | Passou |
| StackTest | Operações aritméticas e lógicas | Passou |
| BasicTest | Acesso aos segmentos de memória | Passou |
| PointerTest | Segmentos pointer, this e that | Passou |
| StaticTest | Variáveis estáticas | Passou |

### Parte 2 — Project 08

| Teste | Funcionalidade | Resultado |
| --- | --- | --- |
| BasicLoop | Rótulos e saltos condicionais | Passou |
| FibonacciSeries | Controle de fluxo e acesso à memória | Passou |
| SimpleFunction | Declaração e retorno de funções | Passou |
| NestedCall | Chamadas de funções aninhadas | Passou |
| FibonacciElement | Recursão, bootstrap e múltiplos arquivos | Passou |
| StaticsTest | Separação de variáveis estáticas por arquivo | Passou |

**Resultado: 11 de 11 testes oficiais aprovados.**

[CPU Emulator — Nand2Tetris](https://nand2tetris.github.io/web-ide/cpu/)

## 9. Controle de versão

O projeto utiliza Git e GitHub para controle de versão.

A tag `parte1` identifica a conclusão da primeira etapa do projeto.

## 10. Repositório

[VMTranslator — GitHub](https://github.com/ednacristinareserva/vmtranslator)

## 11. Referências

- [Nand2Tetris — The Elements of Computing Systems](https://www.nand2tetris.org/)
- [Nand2Tetris — Software Suite](https://www.nand2tetris.org/software)

## 12. Vídeo de demonstração

[Assista ao vídeo de demonstração do VMTranslator](https://drive.google.com/file/d/1hbnwxF_xFhOrtdrGKjHExHGs0jCb4txR/view)
