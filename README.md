# AIquerque

> Estratégia clássica, inteligência moderna.

**Versão:** v0.2.3 — Fase 02, etapa 2.3: estrutura do tabuleiro  
**Integrante:** Kauan Gutierrez Santos Estacio  
**Instituição:** Instituto Federal de Sergipe — Campus Itabaiana  
**Curso:** Ciência da Computação | **Disciplina:** Inteligência Artificial

## 1. Descrição e objetivos

AIquerque combina AI (Artificial Intelligence) e Alquerque, um jogo ancestral das damas. A proposta é desenvolver um jogo de damas com um adversário computacional capaz de avaliar jogadas futuras. O tema escolhido é **Busca Competitiva e Jogos**.

O objetivo é implementar um jogo interativo com Minimax e poda Alfa-Beta, aplicando orientação a objetos, testes unitários e versionamento incremental. A estrutura inicial foi concluída na Fase 01. A versão atual representa peças comuns e damas pela classe `Piece`, jogadas completas pela classe `Move` e o estado do tabuleiro pela classe `Board`. O tabuleiro inicial é exibido no terminal; movimentação, capturas e IA ainda não foram implementadas.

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
│   ├── piece.py
│   ├── move.py
│   └── board.py
├── docs/
│   ├── definicao-projeto.pdf
│   ├── definicao-projeto.docx
│   ├── diagrama-classes.puml
│   ├── diagrama-classes.png
│   ├── testes-fase01.txt
│   ├── testes-etapa02-01.txt
│   ├── testes-etapa02-02.txt
│   └── testes-etapa02-03.txt
├── tests/
│   ├── __init__.py
│   ├── test_startup.py
│   ├── test_piece.py
│   ├── test_move.py
│   └── test_board.py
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
| `aiquerque/move.py` | Representa o caminho e as capturas de um turno completo. |
| `aiquerque/board.py` | Armazena, consulta, copia e exibe o tabuleiro. |
| `docs/` | Documentação, UML e evidências de testes. |
| `docs/definicao-projeto.pdf` | Documento exigido na primeira entrega. |
| `docs/definicao-projeto.docx` | Versão editável do documento. |
| `docs/diagrama-classes.puml` | Fonte textual editável do UML planejado. |
| `docs/diagrama-classes.png` | Visualização do UML, sem precisar instalar PlantUML. |
| `docs/testes-fase01.txt` | Log da execução interna da estrutura inicial. |
| `docs/testes-etapa02-01.txt` | Evidência da inicialização, dos testes e da promoção na v0.2.1. |
| `docs/testes-etapa02-02.txt` | Evidência dos testes de regressão e dos testes de Move na v0.2.2. |
| `docs/testes-etapa02-03.txt` | Evidências de execução do tabuleiro, testes e cópia. |
| `tests/` | Testes automatizados separados do código principal. |
| `tests/__init__.py` | Identifica o pacote de testes. |
| `tests/test_startup.py` | Valida versão e mensagem de inicialização. |
| `tests/test_piece.py` | Testa a criação, a validação, o encapsulamento e a promoção das peças. |
| `tests/test_move.py` | Valida a estrutura das jogadas, as coordenadas e a imutabilidade. |
| `tests/test_board.py` | Testa as 64 casas, posicionamento, consultas, contagens, cópias e representação textual. |
| `main.py` | Ponto de entrada do programa. |
| `README.md` | Manual cumulativo do projeto. |
| `requirements.txt` | Dependências externas; atualmente apenas comentários. |
| `.gitignore` | Impede publicar ambiente virtual, caches e arquivos locais. |

## 4. Arquitetura planejada

![Diagrama de classes planejado](docs/diagrama-classes.png)

O UML da Fase 01 representa a arquitetura planejada. `Piece` e `Move` já estão implementadas; `Board` está parcialmente implementada (estado, composição e cópia); as demais classes continuam planejadas. Os atributos públicos e a operação `promote()` coincidem com o UML original, que permanece válido. `Move` contém `path` e `captures`, conforme o diagrama.

| Classe | Responsabilidade |
|---|---|
| `Piece` | Cor, tipo e promoção da peça (implementada). |
| `Move` | Trajeto completo do turno e casas das peças capturadas (implementada). |
| `Board` | Estado das casas e cópia (implementados); movimentos legais e aplicação (planejados). |
| `Game` | Turnos, resultado e controle da partida. |
| `Player` | Contrato de escolha de jogadas. |
| `HumanPlayer` | Jogadas fornecidas pelo usuário. |
| `AIPlayer` | Solicitar decisões ao Minimax. |
| `Minimax` | Busca competitiva e avaliação do tabuleiro. |
| `GameUI` | Interface gráfica, independente do núcleo de regras. |

A composição do tabuleiro já existe. A herança de Player e a separação entre jogo, IA e interface serão implementadas nas fases seguintes. O diagrama será revisto quando o código evoluir.

## 5. Explicação do código atual

### `aiquerque/__init__.py`

`__version__ = "0.2.3"` mantém a identificação da versão em um único local. Na Fase 01, o valor era `0.1.0`; na etapa 2.1, `0.2.1`; na etapa 2.2, `0.2.2`. A docstring explica a finalidade do pacote.

### `main.py`

- `from aiquerque import __version__`: importa a versão, evitando duplicação.
- `from aiquerque.board import Board`: importa a classe do tabuleiro.
- `main()`: exibe o nome, a versão e a mensagem de sucesso; cria um `Board()`, imprime o tabuleiro, a legenda e a contagem de peças de cada cor. Não recebe parâmetros e retorna `None`.
- `print(board)`: chama `Board.__str__()` para transformar o objeto em texto.
- `print()`: escreve mensagens no terminal; a f-string insere o valor da versão.
- `if __name__ == "__main__"`: só chama `main()` na execução direta, evitando efeitos colaterais quando os testes importam a função.

### `tests/test_startup.py`

- `unittest`: fornece a classe `TestCase` e as verificações `assertEqual`.
- `StringIO`: cria um fluxo de texto em memória.
- `redirect_stdout`: redireciona temporariamente a saída de `print()`.
- `TestStartup(unittest.TestCase)`: agrupa testes e herda os mecanismos do unittest.
- `test_version()`: compara a versão com `0.2.3`; a expectativa acompanha a versão de cada incremento.
- `test_main_output()`: executa `main()` dentro do redirecionamento e compara a saída completa com todas as linhas esperadas, incluindo o tabuleiro e as contagens.
- `unittest.main()`: permite executar os testes diretamente pelo módulo.

### `aiquerque/piece.py` — classe `Piece`

A classe representa uma peça individual. A posição da peça é responsabilidade de `Board`, evitando duplicar coordenadas. Não há regras de movimento neste arquivo.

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

A promoção é idempotente: chamar `promote()` novamente não altera uma peça já promovida. A classe não verifica a linha do tabuleiro: esse controle será implementado em `Board` nas próximas etapas. Os sublinhados indicam uso interno por convenção em Python; as propriedades protegem a interface pública, não tornam os atributos internos inacessíveis.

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

### `aiquerque/move.py` — classe `Move`

A classe armazena os dados de um turno completo, sem consultar ou modificar o tabuleiro. As coordenadas são pares `(linha, coluna)` com valores inteiros de 0 a 7. O caminho contém a origem e cada chegada, enquanto as capturas contêm as casas das peças adversárias, na ordem dos saltos. O uso de tuplas evita alterações acidentais durante as futuras simulações da IA.

| Elemento | Explicação |
|---|---|
| `from dataclasses import dataclass` | Importa um recurso nativo que gera o construtor, a comparação por conteúdo e a representação textual da classe. |
| `Square = tuple[int, int]` | Alias de tipo para identificar coordenadas compostas por dois inteiros; não cria uma classe. |
| `_validate_square(square)` | Função interna que verifica se a casa é uma tupla de tamanho 2 e se cada coordenada é um inteiro entre 0 e 7. Retorna `None` ou lança `ValueError`. |
| `isinstance(square, tuple)` | Verifica o formato da casa; listas não são aceitas. |
| `type(coordinate) is not int` | Rejeita valores não inteiros, inclusive booleanos (que em Python são subclasses de `int`). |
| `@dataclass(frozen=True)` | Gera métodos básicos e bloqueia a reatribuição normal dos atributos. Como as coordenadas também são tuplas de inteiros, os dados ficam imutáveis. |
| `path: tuple[Square, ...]` | Tupla de coordenadas da origem e de todas as chegadas; `...` indica comprimento variável. |
| `captures: tuple[Square, ...] = ()` | Tupla de casas capturadas; o valor padrão vazio representa uma jogada comum. |
| `__post_init__(self)` | Método chamado automaticamente pelo construtor gerado; verifica os dados antes que a instância seja utilizada. |
| `len(self.path) < 2` | Rejeita caminhos sem origem e chegada. |
| `self.path + self.captures` | Une temporariamente as duas tuplas para validar todas as casas, sem alterar os atributos. |
| `not self.captures` | Identifica uma jogada sem captura; nesse caso, o caminho precisa de exatamente duas casas. |
| `len(self.captures) != len(self.path) - 1` | Garante uma captura registrada por salto quando o turno contém capturas. |
| `raise ValueError(...)` | Sinaliza uma representação inválida. |

O construtor aceita tuplas, não listas. Uma tupla com uma única coordenada capturada exige vírgula final: `((4, 1),)`. A comparação gerada por `dataclass` permite comparar duas jogadas pelo conteúdo, mesmo que sejam objetos diferentes. Isso será útil para conferir se uma jogada está entre as alternativas legais de `Board`.

Exemplos:

```python
from aiquerque.move import Move

# Movimentação comum: origem e destino.
normal = Move(((5, 0), (4, 1)))

# Captura simples: salto e casa da peça capturada.
single = Move(((5, 0), (3, 2)), ((4, 1),))

# Captura consecutiva: dois saltos em um único turno.
double = Move(((5, 0), (3, 2), (1, 4)), ((4, 1), (2, 3)))

print(double.path)
print(double.captures)
```

A classe valida a representação, não a legalidade completa. Uma jogada com coordenadas dentro dos limites ainda pode ser proibida (por exemplo, deslocamento horizontal, destino ocupado, peça adversária ausente ou captura obrigatória ignorada). `Board` será responsável por verificar essas condições e aplicar as jogadas; `Move` não realiza capturas nem promoções.

### `tests/test_move.py`

- `unittest` oferece `TestCase` e o executor de testes; `FrozenInstanceError` é a exceção gerada ao tentar reatribuir um atributo de uma dataclass congelada.
- `TestMove` reúne 13 testes independentes da representação da jogada.
- `assertEqual` e `assertNotEqual` comparam coordenadas, quantidades e jogadas completas.
- `assertRaises` verifica as exceções esperadas; `subTest` identifica cada entrada inválida em testes parametrizados por laços.
- `unittest.main()` permite executar o módulo diretamente.

Os cenários individuais estão descritos na seção 9.

### `aiquerque/board.py` — classe `Board`

A matriz `_cells` tem oito listas independentes de oito elementos. Cada casa contém `None` (vazia) ou uma instância de `Piece`. O tabuleiro é responsável pelas posições; a peça mantém a cor e seu estado de promoção.

| Elemento | Explicação |
|---|---|
| `from .move import Square, _validate_square` | Reutiliza o tipo de coordenada e a função de validação interna do pacote, evitando duplicar as regras de formato e limites. |
| `from .piece import Piece` | Permite criar e consultar objetos que representam as peças. |
| `__init__(setup=True)` | Cria 64 casas vazias; se `setup` for verdadeiro, posiciona as 24 peças comuns. Rejeita valores não booleanos. |
| `[None for _ in range(8)]` | Cria uma linha com oito casas vazias; a compreensão externa cria oito linhas independentes. `_` indica uma variável de repetição não utilizada. |
| `(row + col) % 2 == 1` | Identifica casas escuras pelo resto ímpar da soma das coordenadas. |
| `row < 3` / `row > 4` | Coloca pretas nas linhas 0 a 2 e brancas nas linhas 5 a 7. |
| `_cells` | Matriz interna de objetos `Piece` ou `None`. O sublinhado indica uso interno por convenção. |
| `cells` | Propriedade de leitura que converte linhas e matriz em tuplas, impedindo substituir casas por essa interface. É uma visão superficial: as peças continuam mutáveis. |
| `get_piece(square)` | Valida e desempacota `(linha, coluna)`; retorna a peça original ou `None`. |
| `place_piece(square, piece)` | Posiciona uma peça em casa escura vazia; rejeita coordenadas inválidas, objetos de outro tipo, casas ocupadas e a mesma instância repetida no tabuleiro. Não é uma jogada. |
| `any(cell is piece for cell in line)` | Verifica se a identidade do objeto já aparece na linha; evita que uma peça ocupe duas casas. |
| `count_pieces(color)` | Percorre a matriz e soma peças da cor solicitada, incluindo damas; rejeita cores inválidas. |
| `copy()` | Cria um tabuleiro vazio e novas instâncias de cada peça, preservando cor, promoção e posição. |
| `__str__()` | Converte a matriz em texto com coordenadas, `b`/`p` para peças comuns, `B`/`P` para damas e `.` para casas vazias. |
| `enumerate()` / `join()` | Obtém o índice da linha e concatena os símbolos e linhas em uma string. |

A cópia independente será importante para simular jogadas no Minimax sem alterar o estado da partida real. As propriedades `cells` e `get_piece()` não criam cópias das peças: quando for necessário isolar o estado de uma simulação, use `copy()`.

Exemplo de uso:

```python
from aiquerque.board import Board
from aiquerque.piece import Piece

board = Board()
print(board)
print(board.count_pieces("white"))  # 12
print(board.get_piece((0, 1)).color)  # black

# Cenário artificial para testar uma peça promovida.
empty = Board(setup=False)
empty.place_piece((5, 0), Piece("white"))
clone = empty.copy()
clone.get_piece((5, 0)).promote()
print(empty.get_piece((5, 0)).is_king)  # False
print(clone.get_piece((5, 0)).is_king)  # True
```

`place_piece()` é um método de preparação de cenários: não aplica regras de movimentação, promoção, turnos ou limite de material de uma partida real. `legal_moves()` e `apply_move()` permanecem planejados no UML da Fase 01. A arquitetura original continua válida como planejamento.

### `tests/test_board.py`

`TestBoard(unittest.TestCase)` contém 18 testes independentes. `assertEqual` compara valores, `assertIs` e `assertIsNot` comparam identidades, `assertIsNone` verifica casas vazias, `assertIsInstance` verifica tipos, `assertTrue`/`assertFalse` verificam condições e `assertRaises` verifica erros esperados. `subTest` identifica entradas ou casas específicas nos laços. `all` verifica se todas as condições são verdadeiras; `sum` conta casas vazias e `id` identifica instâncias. Os cenários são descritos na seção 9.

## 6. Regras planejadas do jogo

Variante didática de damas, não uma implementação integral das regras brasileiras oficiais:

- Tabuleiro 8 × 8; 12 peças de cada lado nas casas escuras. Brancas começam.
- Peça comum avança uma casa diagonal; captura por salto de duas casas para frente sobre um adversário, com destino vazio.
- Captura é obrigatória, mas não se exige a sequência com maior número de capturas. Se houver nova captura pela mesma peça, o turno deve continuar.
- Ao atingir a última linha, a peça vira dama e o turno termina, mesmo se houver possibilidade de nova captura.
- Damas se movem uma casa diagonal e capturam por salto de duas casas em qualquer direção.
- O jogador sem peças ou sem movimentos legais perde.
- Empate após três ocorrências do mesmo tabuleiro e jogador da vez (contadas entre turnos completos), ou 40 turnos individuais consecutivos sem captura nem promoção. Vitória tem precedência sobre empate.

A representação e a promoção da peça foram validadas na etapa 2.1; a representação de jogadas foi validada na etapa 2.2; a configuração inicial do tabuleiro foi implementada e testada internamente na etapa 2.3. As regras de movimentação, captura, momento da promoção e encerramento da partida ainda não foram implementadas.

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

Dois testes aprovados, zero falhas. Importação de Tkinter validada; abertura da janela não testada no ambiente interno. Consulte [log interno](docs/testes-fase01.txt).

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

**Validação local da etapa 2.1:** concluída.

### Etapa 2.2 — classe Move (v0.2.2)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_normal_move` | Origem e destino armazenados, sem capturas. |
| `test_single_capture` | Um salto e uma casa capturada armazenados. |
| `test_multiple_captures` | Dois saltos e duas capturas representados no mesmo turno. |
| `test_short_path` | Caminho vazio ou com apenas uma casa lança `ValueError`. |
| `test_invalid_coordinate_format` | Casas com formato inadequado lançam `ValueError`. |
| `test_invalid_coordinate_type` | Booleanos, números fracionários e outros tipos inválidos são rejeitados. |
| `test_coordinate_out_of_bounds` | Coordenadas negativas ou maiores que 7 são rejeitadas. |
| `test_invalid_capture_coordinate` | Casas capturadas fora do tabuleiro são rejeitadas. |
| `test_mutable_sequences_rejected` | Listas não são aceitas como caminho ou capturas. |
| `test_multiple_steps_without_capture` | Vários deslocamentos sem captura são rejeitados. |
| `test_inconsistent_capture_count` | Quantidade incompatível de saltos e capturas lança `ValueError`. |
| `test_immutable_move` | Reatribuir `path` ou `captures` lança `FrozenInstanceError`. |
| `test_equality_by_value` | Jogadas de mesmo conteúdo são iguais; conteúdo diferente não é igual. |

Execução completa, isolada e individual:

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_move -v
.\.venv\Scripts\python.exe -m unittest tests.test_move.TestMove.test_multiple_captures -v
```

Resultado interno em Python 3.13.5: **25 testes aprovados, zero falhas**, incluindo os 12 da etapa anterior e 13 de Move. A suíte isolada passou com 13 testes e o teste individual também passou. Consulte [o log da etapa 2.2](docs/testes-etapa02-02.txt).

Exemplo de saída manual:

```text
Move(path=((5, 0), (4, 1)), captures=())
Move(path=((5, 0), (3, 2), (1, 4)), captures=((4, 1), (2, 3)))
```

**Validação local da etapa 2.2:** concluída. Os testes comprovam a estrutura dos dados, não a legalidade das jogadas. Em caso de erro na execução, confira a pasta atual e o ambiente virtual.

### Etapa 2.3 — classe Board (v0.2.3)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_dimensions` | Oito linhas com oito casas cada. |
| `test_initial_counts` | 12 peças brancas, 12 pretas e 40 casas vazias. |
| `test_initial_positions` | Confere as 64 casas, cores e ausência de damas na configuração inicial. |
| `test_empty_board` | 64 casas vazias com `setup=False`. |
| `test_invalid_setup` | Rejeita configuração que não seja booleana. |
| `test_get_piece` | Distingue casa vazia de peça branca ou preta. |
| `test_invalid_coordinates` | Consulta e inserção rejeitam coordenadas inválidas. |
| `test_place_piece` | Insere uma peça válida sem modificar outra casa. |
| `test_reject_light_square` | Rejeita inserção em casa clara. |
| `test_reject_occupied_square` | Não substitui peça existente. |
| `test_reject_invalid_piece` | Rejeita objeto que não seja Piece. |
| `test_reject_same_instance_twice` | Uma instância não ocupa duas casas. |
| `test_invalid_color` | Rejeita cor desconhecida na contagem. |
| `test_cells_read_only` | Impede substituir casas pela visão em tuplas. |
| `test_independent_pieces_and_boards` | Peças iniciais e tabuleiros não compartilham instâncias. |
| `test_copy_preserves_state` | Cópia mantém cor, promoção e posição, criando objetos independentes. |
| `test_copy_independent` | Alterações na cópia não afetam o original. |
| `test_text_representation` | Texto mostra coordenadas, casas vazias e os quatro tipos de peça. |

Os testes de `Piece` e `Move` permanecem inalterados. `test_version` e `test_main_output` foram ajustados à nova versão e à exibição do tabuleiro.

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_board -v
.\.venv\Scripts\python.exe -m unittest tests.test_board.TestBoard.test_copy_independent -v
```

Resultado interno em Python 3.13.5: **43 testes aprovados, zero falhas** (25 anteriores + 18 de Board). A suíte isolada passou com 18 testes. Consulte [o log da etapa 2.3](docs/testes-etapa02-03.txt).

Saída do programa:

```text
AIquerque - v0.2.3
Ambiente configurado com sucesso!
  0 1 2 3 4 5 6 7
0 . p . p . p . p
1 p . p . p . p .
2 . p . p . p . p
3 . . . . . . . .
4 . . . . . . . .
5 b . b . b . b .
6 . b . b . b . b
7 b . b . b . b .
Legenda: b/p = branca/preta; B/P = damas; . = vazia
Brancas: 12 | Pretas: 12
```

**Validação local da etapa 2.3:**

## 10. Limitações e histórico cumulativo

| Fase | Data original | Situação |
|---|---|---|
| 01 — Definição e estrutura | 26/11/2026 | Concluída conforme confirmação do integrante (v0.1.0). |
| 02 — Corpo do sistema | 03/12/2026 | Em andamento: Piece (v0.2.1) e Move (v0.2.2) validadas localmente; estrutura do Board (v0.2.3) testada internamente. Movimentação e demais regras pendentes. |
| 03 — Cérebro do sistema | 10/12/2026 | Planejada: Minimax, Alfa-Beta e métricas. |
| 04 — Refinamento | A definir | Planejada: interface, testes finais e apresentação. |


## 11. Referências

- IFS — Campus Itabaiana. *Projeto Inteligência Artificial*. Roteiro da disciplina, 2026.
- RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: Uma Abordagem Moderna*. 4. ed. Elsevier (referência indicada no roteiro).
- Documentação Python: https://docs.python.org/3/ (consulta recomendada).
