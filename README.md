# AIquerque

> Estratégia clássica, inteligência moderna.

**Versão:** v0.1.0 — Fase 01: definição geral e estrutura  
**Integrante:** Kauan Gutierrez Santos Estacio  
**Instituição:** Instituto Federal de Sergipe — Campus Itabaiana  
**Curso:** Ciência da Computação | **Disciplina:** Inteligência Artificial

## 1. Descrição e objetivos

AIquerque combina AI (Artificial Intelligence) e Alquerque, um jogo ancestral das damas. A proposta é desenvolver um jogo de damas com um adversário computacional capaz de avaliar jogadas futuras. O tema escolhido é **Busca Competitiva e Jogos**.

O objetivo é implementar um jogo interativo com Minimax e poda Alfa-Beta, aplicando orientação a objetos, testes unitários e versionamento incremental. A versão atual é apenas a estrutura inicial: ainda não existe tabuleiro funcional nem IA.

## 2. Fundamentação e tecnologias

- **Minimax (planejado):** avalia alternativas de jogo, maximizando a pontuação da IA e minimizando-a no turno adversário. A profundidade limitada permite controlar o custo da busca.
- **Poda Alfa-Beta (planejada):** evita explorar ramos que não podem alterar o valor ótimo do Minimax na mesma profundidade.
- **Python 3.10+**: linguagem do projeto, com suporte a POO.
- **Tkinter**: interface gráfica futura, distribuída com instalações Python que incluem Tcl/Tk.
- **unittest**: biblioteca nativa para testes automatizados.
- **Git/GitHub**: controle de versões e repositório público.
- **VS Code**: editor sugerido. Nenhuma dependência externa via pip nesta fase.

## 3. Estrutura de arquivos

```text
AIquerque/
├── aiquerque/
│   └── __init__.py
├── docs/
│   ├── definicao-projeto.pdf
│   ├── definicao-projeto.docx
│   ├── diagrama-classes.puml
│   ├── diagrama-classes.png
│   └── testes-fase01.txt
├── tests/
│   ├── __init__.py
│   └── test_startup.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

| Arquivo/pasta | Finalidade |
|---|---|
| `aiquerque/` | Pacote que receberá o modelo do jogo e a IA. |
| `aiquerque/__init__.py` | Identifica o pacote e centraliza sua versão. |
| `docs/` | Documentação, UML e evidências de testes. |
| `docs/definicao-projeto.pdf` | Documento exigido na primeira entrega. |
| `docs/definicao-projeto.docx` | Versão editável do documento. |
| `docs/diagrama-classes.puml` | Fonte textual editável do UML planejado. |
| `docs/diagrama-classes.png` | Visualização do UML, sem precisar instalar PlantUML. |
| `docs/testes-fase01.txt` | Log da execução interna da estrutura inicial. |
| `tests/` | Testes automatizados separados do código principal. |
| `tests/__init__.py` | Identifica o pacote de testes. |
| `tests/test_startup.py` | Valida versão e mensagem de inicialização. |
| `main.py` | Ponto de entrada do programa. |
| `README.md` | Manual cumulativo do projeto. |
| `requirements.txt` | Dependências externas; atualmente apenas comentários. |
| `.gitignore` | Impede publicar ambiente virtual, caches e arquivos locais. |

## 4. Arquitetura planejada

![Diagrama de classes planejado](docs/diagrama-classes.png)

O UML representa o planejamento, não classes já implementadas.

| Classe | Responsabilidade futura |
|---|---|
| `Piece` | Cor, promoção e identificação da peça. |
| `Move` | Trajeto completo do turno e peças capturadas. |
| `Board` | Estado das casas, movimentos legais, aplicação e cópia. |
| `Game` | Turnos, resultado e controle da partida. |
| `Player` | Contrato de escolha de jogadas. |
| `HumanPlayer` | Jogadas fornecidas pelo usuário. |
| `AIPlayer` | Solicitar decisões ao Minimax. |
| `Minimax` | Busca competitiva e avaliação do tabuleiro. |
| `GameUI` | Interface gráfica, independente do núcleo de regras. |

A composição do tabuleiro, a herança de Player e a separação entre jogo, IA e interface serão implementadas nas fases seguintes. O diagrama será revisto quando o código evoluir.

## 5. Explicação do código atual

### `aiquerque/__init__.py`

`__version__ = "0.1.0"` mantém a identificação da versão em um único local. A docstring explica a finalidade do pacote. Nenhuma regra de jogo foi implementada.

### `main.py`

- `from aiquerque import __version__`: importa a versão, evitando duplicação.
- `main()`: exibe o nome, a versão e a mensagem de sucesso. Não recebe parâmetros e não retorna um valor explícito (retorna `None`).
- `print()`: escreve mensagens no terminal; a f-string insere o valor da versão.
- `if __name__ == "__main__"`: só chama `main()` na execução direta, evitando efeitos colaterais quando os testes importam a função.

### `tests/test_startup.py`

- `unittest`: fornece a classe `TestCase` e as verificações `assertEqual`.
- `StringIO`: cria um fluxo de texto em memória.
- `redirect_stdout`: redireciona temporariamente a saída de `print()`.
- `TestStartup(unittest.TestCase)`: agrupa testes e herda os mecanismos do unittest.
- `test_version()`: compara a versão com `0.1.0`; deverá ser atualizado quando a versão mudar.
- `test_main_output()`: executa `main()` dentro do redirecionamento e compara a saída completa com as duas linhas esperadas.
- `unittest.main()`: permite executar os testes diretamente pelo módulo.

Os comentários e docstrings explicam as responsabilidades, escolhas e verificações. A simplicidade tem prioridade sobre abstrações desnecessárias.

## 6. Regras planejadas do jogo

Variante didática de damas, não uma implementação integral das regras brasileiras oficiais:

- Tabuleiro 8 × 8; 12 peças de cada lado nas casas escuras. Brancas começam.
- Peça comum avança uma casa diagonal; captura por salto de duas casas para frente sobre um adversário, com destino vazio.
- Captura é obrigatória, mas não se exige a sequência com maior número de capturas. Se houver nova captura pela mesma peça, o turno deve continuar.
- Ao atingir a última linha, a peça vira dama e o turno termina, mesmo se houver possibilidade de nova captura.
- Damas se movem uma casa diagonal e capturam por salto de duas casas em qualquer direção.
- O jogador sem peças ou sem movimentos legais perde.
- Empate após três ocorrências do mesmo tabuleiro e jogador da vez (contadas entre turnos completos), ou 40 turnos individuais consecutivos sem captura nem promoção. Vitória tem precedência sobre empate.

Essas decisões serão validadas na Fase 02.

## 7. IA planejada

Minimax com profundidade limitada; avaliação inicial por diferença de material, atribuindo peso 1 a peças comuns e 3 a damas. Vitória, derrota e empate terão tratamento terminal próprio. Uma sequência de capturas representa um único turno na árvore de busca. A poda Alfa-Beta será implementada e comparada com a versão sem poda. Nenhum algoritmo foi implementado nesta versão.

## 8. Instalação e execução (Windows / PowerShell)

Abra a pasta que contém `main.py` no VS Code. Verifique Python e Git:

```powershell
python --version
git --version
python -m venv .venv
```

Não é necessário ativar o ambiente virtual. Use seu executável diretamente, evitando bloqueio de scripts do PowerShell:

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m tkinter
```

O último comando deve abrir uma janela de demonstração do Tkinter. Feche-a para retornar ao terminal. Caso o Python não seja encontrado, verifique sua instalação e PATH. Em Linux, use `python3 -m venv .venv` e `.venv/bin/python` (Tkinter pode exigir pacote do sistema).

## 9. Testes e resultados

| Teste | Cenário | Esperado |
|---|---|---|
| `test_version` | Importar a versão do pacote | `0.1.0` |
| `test_main_output` | Executar a função `main()` | Nome, versão e mensagem de sucesso |

Teste isolado: `python -m unittest tests.test_startup.TestStartup.test_main_output -v` (ou use o executável do ambiente virtual).

Resultado interno em Python 3.13.5:

```text
AIquerque - v0.1.0
Ambiente configurado com sucesso!
Ran 2 tests
OK
```

## 10. Limitações e histórico cumulativo

| Fase | Data original | Situação |
|---|---|---|
| 01 — Definição e estrutura | 26/11/2026 | Estrutura e documentação preparadas; validação local e GitHub pendentes. |
| 02 — Corpo do sistema | 03/12/2026 | Planejada: tabuleiro, regras e testes. |
| 03 — Cérebro do sistema | 10/12/2026 | Planejada: Minimax, Alfa-Beta e métricas. |
| 04 — Refinamento | 17/02/2027 (a confirmar) | Planejada: interface, testes finais e apresentação. |

## 11. Referências e transparência

- IFS — Campus Itabaiana. *Projeto Inteligência Artificial*. Roteiro da disciplina, 2026.
- RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: Uma Abordagem Moderna*. 4. ed. Elsevier (referência indicada no roteiro).
- Documentação Python: https://docs.python.org/3/ (consulta recomendada).