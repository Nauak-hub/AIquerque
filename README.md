# AIquerque

> Estratégia clássica, inteligência moderna.

**Versão:** v0.2.1 — Fase 02, etapa 2.1: representação das peças  
**Integrante:** Kauan Gutierrez Santos Estacio  
**Instituição:** Instituto Federal de Sergipe — Campus Itabaiana  
**Curso:** Ciência da Computação | **Disciplina:** Inteligência Artificial

## 1. Descrição e objetivos

AIquerque combina AI (Artificial Intelligence) e Alquerque, um jogo ancestral das damas. A proposta é desenvolver um jogo de damas com um adversário computacional capaz de avaliar jogadas futuras. O tema escolhido é **Busca Competitiva e Jogos**.

O objetivo é implementar um jogo interativo com Minimax e poda Alfa-Beta, aplicando orientação a objetos, testes unitários e versionamento incremental. A estrutura inicial foi concluída na Fase 01. A versão atual representa peças comuns e damas pela classe `Piece`; ainda não existe tabuleiro funcional nem IA.

## 2. Fundamentação e tecnologias

- **Minimax (planejado):** avalia alternativas de jogo, maximizando a pontuação da IA e minimizando-a no turno adversário. A profundidade limitada permite controlar o custo da busca.
- **Poda Alfa-Beta (planejada):** evita explorar ramos que não podem alterar o valor ótimo do Minimax na mesma profundidade.
- **Python 3.10+**: linguagem do projeto, com suporte a POO.
- **Tkinter**: interface gráfica futura, distribuída com instalações Python que incluem Tcl/Tk.
- **unittest**: biblioteca nativa para testes automatizados.
- **Git/GitHub**: controle de versões e repositório público.
- **VS Code**: editor sugerido. Nenhuma dependência externa via pip até esta etapa.

## 3. Estrutura de arquivos

```text
AIquerque/
├── aiquerque/
│   ├── __init__.py
│   └── piece.py
├── docs/
│   ├── definicao-projeto.pdf
│   ├── definicao-projeto.docx
│   ├── diagrama-classes.puml
│   ├── diagrama-classes.png
│   ├── testes-fase01.txt
│   └── testes-etapa02-01.txt
├── tests/
│   ├── __init__.py
│   ├── test_startup.py
│   └── test_piece.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

| Arquivo/pasta | Finalidade |
|---|---|
| `aiquerque/` | Pacote do modelo do jogo e da futura IA. |
| `aiquerque/__init__.py` | Identifica o pacote e centraliza sua versão. |
| `aiquerque/piece.py` | Representa a cor, o tipo e a promoção de uma peça. |
| `docs/` | Documentação, UML e evidências de testes. |
| `docs/definicao-projeto.pdf` | Documento exigido na primeira entrega. |
| `docs/definicao-projeto.docx` | Versão editável do documento. |
| `docs/diagrama-classes.puml` | Fonte textual editável do UML planejado. |
| `docs/diagrama-classes.png` | Visualização do UML, sem precisar instalar PlantUML. |
| `docs/testes-fase01.txt` | Log da execução interna da estrutura inicial. |
| `docs/testes-etapa02-01.txt` | Evidência da inicialização, dos testes e da promoção na v0.2.1. |
| `tests/` | Testes automatizados separados do código principal. |
| `tests/__init__.py` | Identifica o pacote de testes. |
| `tests/test_startup.py` | Valida versão e mensagem de inicialização. |
| `tests/test_piece.py` | Testa a criação, a validação, o encapsulamento e a promoção das peças. |
| `main.py` | Ponto de entrada do programa. |
| `README.md` | Manual cumulativo do projeto. |
| `requirements.txt` | Dependências externas; atualmente apenas comentários. |
| `.gitignore` | Impede publicar ambiente virtual, caches e arquivos locais. |

## 4. Arquitetura planejada

![Diagrama de classes planejado](docs/diagrama-classes.png)

O UML da Fase 01 representa a arquitetura planejada. `Piece` já está implementada; as demais classes continuam planejadas. Os atributos públicos e a operação `promote()` coincidem com o UML original.

| Classe | Responsabilidade |
|---|---|
| `Piece` | Cor, tipo e promoção da peça (implementada). |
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

`__version__ = "0.2.1"` mantém a identificação da versão em um único local. Na Fase 01, o valor era `0.1.0`. A docstring explica a finalidade do pacote.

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
- `test_version()`: compara a versão com `0.2.1`; a expectativa foi atualizada de `0.1.0` para a versão atual.
- `test_main_output()`: executa `main()` dentro do redirecionamento e compara a saída completa com as duas linhas esperadas.
- `unittest.main()`: permite executar os testes diretamente pelo módulo.

### `aiquerque/piece.py` — classe `Piece`

A classe representa uma peça individual. A posição da peça será responsabilidade de `Board`, evitando duplicar coordenadas. Não há regras de movimento neste arquivo.

| Elemento | Explicação |
|---|---|
| `class Piece` | Define o modelo usado para criar instâncias independentes de peças. |
| `__init__(self, color, is_king=False)` | Inicializa a instância; recebe `white` ou `black` e um booleano opcional. Por padrão cria uma peça comum. |
| `self` | Referência à própria instância, não a todas as peças. |
| `if color not in ("white", "black")` | Rejeita cores inválidas com `ValueError`. |
| `isinstance(is_king, bool)` | Garante que o tipo da peça seja representado por um booleano, e não por texto ou número. |
| `_color` | Atributo interno que armazena a cor. |
| `_is_king` | Atributo interno que armazena o estado da promoção. |
| `@property` | Permite ler `piece.color` e `piece.is_king` sem chamar métodos explicitamente; sem setter, a atribuição pública é bloqueada. |
| `color` | Retorna a cor como string. |
| `is_king` | Retorna o estado como `True` (dama) ou `False` (comum). |
| `promote()` | Altera `_is_king` para `True`, sem modificar a cor; não retorna valor explícito. |
| `: str`, `: bool`, `-> None` | Anotações de tipos que documentam parâmetros e retornos; as validações são feitas pelo código. |

A promoção é idempotente: chamar `promote()` novamente não altera uma peça já promovida. A classe não verifica a linha do tabuleiro: esse controle será feito por `Board`. Os sublinhados indicam uso interno por convenção em Python; as propriedades protegem a interface pública, não tornam os atributos internos inacessíveis.

Exemplo de utilização:

```python
from aiquerque.piece import Piece

piece = Piece("white")
print(piece.color, piece.is_king)  # white False
piece.promote()
print(piece.color, piece.is_king)  # white True
```

`Piece("black", is_king=True)` permite criar uma dama diretamente, útil para configurar cenários de teste.

### `tests/test_piece.py`

- `TestPiece` herda de `unittest.TestCase` para reunir os testes da classe.
- Cada método `test_...` cria suas próprias peças, sem depender da execução de outros testes.
- `assertEqual`, `assertTrue` e `assertFalse` verificam os valores esperados.
- `assertRaises` valida se operações inválidas produzem a exceção esperada.
- `subTest` verifica diferentes entradas em um mesmo método, identificando a entrada em caso de falha.
- `unittest.main()` permite executar o módulo isoladamente.

Os dez métodos de teste são detalhados na seção 9.

## 6. Regras planejadas do jogo

Variante didática de damas, não uma implementação integral das regras brasileiras oficiais:

- Tabuleiro 8 × 8; 12 peças de cada lado nas casas escuras. Brancas começam.
- Peça comum avança uma casa diagonal; captura por salto de duas casas para frente sobre um adversário, com destino vazio.
- Captura é obrigatória, mas não se exige a sequência com maior número de capturas. Se houver nova captura pela mesma peça, o turno deve continuar.
- Ao atingir a última linha, a peça vira dama e o turno termina, mesmo se houver possibilidade de nova captura.
- Damas se movem uma casa diagonal e capturam por salto de duas casas em qualquer direção.
- O jogador sem peças ou sem movimentos legais perde.
- Empate após três ocorrências do mesmo tabuleiro e jogador da vez (contadas entre turnos completos), ou 40 turnos individuais consecutivos sem captura nem promoção. Vitória tem precedência sobre empate.

A representação e a promoção da peça foram validadas na etapa 2.1. As regras de movimentação, captura, momento da promoção e encerramento da partida ainda não foram implementadas.

## 7. IA planejada

Minimax com profundidade limitada; avaliação inicial por diferença de material, atribuindo peso 1 a peças comuns e 3 a damas. Vitória, derrota e empate terão tratamento terminal próprio. Uma sequência de capturas representa um único turno na árvore de busca. A poda Alfa-Beta será implementada e comparada com a versão sem poda. Nenhum algoritmo de IA foi implementado nesta versão.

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

### Fase 01 — resultado histórico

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

Dois testes aprovados, zero falhas. Importação de Tkinter validada. Consulte [log interno](docs/testes-fase01.txt).

### Etapa 2.1 — classe Piece (v0.2.1)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_white_piece` | Peça branca criada como comum. |
| `test_black_piece` | Peça preta criada como comum. |
| `test_create_king` | Dama criada diretamente em ambas as cores. |
| `test_invalid_color` | Cor inválida lança `ValueError`. |
| `test_invalid_king_value` | Tipo de promoção inválido lança `ValueError`. |
| `test_promote` | Peça vira dama, sem mudar sua cor. |
| `test_promote_twice` | Segunda promoção conserva o estado. |
| `test_independent_pieces` | A promoção de uma peça não modifica outra instância. |
| `test_color_read_only` | Alteração direta da propriedade `color` lança `AttributeError`. |
| `test_king_read_only` | Alteração direta da propriedade `is_king` lança `AttributeError`. |

Os dois testes de inicialização foram mantidos, com atualização da versão esperada em `test_version`.

Execute todos os testes ou somente os testes da peça:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_piece -v
.\.venv\Scripts\python.exe -m unittest tests.test_piece.TestPiece.test_promote -v
```

Resultado interno (Python 3.13.5): **12 testes aprovados, zero falhas** (10 novos + 2 de inicialização). A suíte isolada de `Piece` também passou com 10 testes. Consulte [o log da etapa 2.1](docs/testes-etapa02-01.txt).

Demonstração manual no terminal:

```powershell
.\.venv\Scripts\python.exe -c "from aiquerque.piece import Piece; p=Piece('white'); print('Antes:', p.color, p.is_king); p.promote(); print('Depois:', p.color, p.is_king)"
```

Resultado interno e esperado localmente:

```text
Antes: white False
Depois: white True
```

Exemplo de entrada inválida: `Piece("red")` produz `ValueError: A cor deve ser 'white' ou 'black'.` Trata-se de um erro esperado e validado pela suíte.

Não há resultados de partidas ou métricas de IA. Em caso de erro na execução, confira a pasta atual e o ambiente virtual.

## 10. Limitações e histórico cumulativo

| Fase | Data original | Situação |
|---|---|---|
| 01 — Definição e estrutura | 26/11/2026 | Concluída conforme confirmação do integrante (v0.1.0). |
| 02 — Corpo do sistema | 03/12/2026 | Em andamento: classe Piece implementada e testada internamente (v0.2.1). Tabuleiro e demais regras pendentes. |
| 03 — Cérebro do sistema | 10/12/2026 | Planejada: Minimax, Alfa-Beta e métricas. |
| 04 — Refinamento | A definir | Planejada: interface, testes finais e apresentação. |


## 11. Referências

- IFS — Campus Itabaiana. *Projeto Inteligência Artificial*. Roteiro da disciplina, 2026.
- RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: Uma Abordagem Moderna*. 4. ed. Elsevier (referência indicada no roteiro).
- Documentação Python: https://docs.python.org/3/ (consulta recomendada).
