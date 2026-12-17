# AIquerque

> Estratégia clássica, inteligência moderna.

**Versão:** v1.0.0 — Fase 04: interface gráfica e validação final  
**Integrante:** Kauan Gutierrez Santos Estacio  | Hugo Reis Santana
**Instituição:** Instituto Federal de Sergipe — Campus Itabaiana  
**Curso:** Ciência da Computação | **Disciplina:** Inteligência Artificial

## 1. Descrição e objetivos

AIquerque combina AI (Artificial Intelligence) e Alquerque, um jogo ancestral das damas. A proposta é desenvolver um jogo de damas com um adversário computacional capaz de avaliar jogadas futuras. O tema escolhido é **Busca Competitiva e Jogos**.

O objetivo é implementar um jogo interativo com Minimax e poda Alfa-Beta, aplicando orientação a objetos, testes unitários e versionamento incremental. A estrutura inicial foi concluída na Fase 01. A versão atual representa peças comuns e damas pela classe `Piece`, jogadas completas pela classe `Move` e o estado do tabuleiro pela classe `Board`. O tabuleiro é exibido no terminal e permite gerar, validar e aplicar deslocamentos comuns e capturas simples ou consecutivas de peças comuns e damas, respeitando a captura obrigatória e a promoção automática. A classe abstrata `Player` define o contrato dos jogadores; `HumanPlayer` permite escolher uma jogada pelo terminal e `Game` controla a vez, os turnos completos e o encerramento por vitória ou empate. A função `run_match()` integra o modelo a uma partida completa entre dois jogadores humanos pelo terminal, com seleção numerada e saída voluntária. A etapa 2.10 consolidou o núcleo com testes integrados, partidas reproduzíveis e um diagrama atualizado da arquitetura implementada. A parte 1 da Fase 03 implementou avaliação de material, estados sucessores e Minimax sem poda. A parte 2 integra poda Alfa-Beta, AIPlayer, dificuldades e partidas com IA. A Fase 04 adiciona uma interface gráfica Tkinter com seleção por mouse, indicadores de busca e os três modos de partida.

## 2. Fundamentação e tecnologias

- **Avaliação heurística de material:** atribui peso 1 a peças comuns e 3 a damas, calculando a diferença entre o material da cor avaliada e o adversário.
- **Minimax:** avalia alternativas de jogo, maximizando a pontuação da IA e minimizando-a no turno adversário. A profundidade limitada permite controlar o custo da busca.
- **Poda Alfa-Beta:** evita explorar ramos que não podem alterar o valor ótimo do Minimax na mesma profundidade.
- **Python 3.10+**: linguagem do projeto, com suporte a POO.
- **Tkinter**: interface gráfica implementada, distribuída com instalações Python que incluem Tcl/Tk.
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
│   ├── board.py
│   ├── player.py
│   ├── game.py
│   ├── terminal.py
│   ├── evaluation.py
│   ├── minimax.py
│   ├── ai_player.py
│   └── gui.py
├── docs/
│   ├── definicao-projeto.pdf
│   ├── definicao-projeto.docx
│   ├── diagrama-classes.puml
│   ├── diagrama-classes.png
│   ├── diagrama-classes-fase02.puml
│   ├── diagrama-classes-fase02.dot
│   ├── diagrama-classes-fase02.png
│   ├── testes-fase01.txt
│   ├── testes-etapa02-01.txt
│   ├── testes-etapa02-02.txt
│   ├── testes-etapa02-03.txt
│   ├── testes-etapa02-04.txt
│   ├── testes-etapa02-05.txt
│   ├── testes-etapa02-06.txt
│   ├── testes-etapa02-07.txt
│   ├── testes-etapa02-08.txt
│   ├── testes-etapa02-09.txt
│   ├── testes-etapa02-10.txt
│   ├── testes-etapa03-01.txt
│   ├── testes-fase03-parte1.txt
│   ├── testes-fase03-parte2.txt
│   ├── diagrama-classes-fase03.puml
│   ├── diagrama-classes-final.puml
│   ├── interface-v1.png
│   ├── testes-fase04.txt
│   ├── apresentacao.pptx
│   └── roteiro-apresentacao.pdf
├── tests/
│   ├── __init__.py
│   ├── test_startup.py
│   ├── test_piece.py
│   ├── test_move.py
│   ├── test_board.py
│   ├── test_movement.py
│   ├── test_capture.py
│   ├── test_king.py
│   ├── test_player.py
│   ├── test_game.py
│   ├── test_result.py
│   ├── test_terminal.py
│   ├── test_phase02.py
│   ├── test_evaluation.py
│   ├── test_minimax.py
│   ├── test_ai.py
│   └── test_gui.py
├── main.py
├── benchmark.py
├── README.md
├── requirements.txt
└── .gitignore
```

| Arquivo/pasta | Finalidade |
|---|---|
| `aiquerque/` | Pacote do modelo do jogo e dos componentes de IA. |
| `aiquerque/__init__.py` | Identifica o pacote e centraliza sua versão. |
| `aiquerque/piece.py` | Representa a cor, o tipo e a promoção de uma peça. |
| `aiquerque/move.py` | Representa o caminho e as capturas de um turno completo. |
| `aiquerque/board.py` | Armazena, consulta, copia e exibe o tabuleiro; gera e aplica movimentos comuns, capturas completas e promoção. |
| `aiquerque/player.py` | Define Player e HumanPlayer, incluindo escolha humana. |
| `aiquerque/game.py` | Gerencia a partida, a vez, os turnos válidos, o histórico de posições e o resultado. |
| `aiquerque/terminal.py` | Integra o ciclo de partida, exibição, seleção, resultado e saída voluntária. |
| `aiquerque/gui.py` | Interface Tkinter, seleção de caminho e coordenação da IA. |
| `tests/test_gui.py` | Testes de seleção e integração gráfica. |
| `docs/diagrama-classes-final.puml` | UML final com GameUI e MoveSelection. |
| `docs/interface-v1.png` | Captura da interface executada em display virtual. |
| `docs/testes-fase04.txt` | Evidências de testes e benchmark final. |
| `docs/apresentacao.pptx` | Slides do projeto. |
| `docs/roteiro-apresentacao.pdf` | Roteiro de fala e demonstração. |
| `aiquerque/ai_player.py` | Agente e dificuldades. |
| `tests/test_ai.py` | Poda, equivalência e integração. |
| `benchmark.py` | Compara tempo, nós e cortes. |
| `docs/testes-fase03-parte2.txt` | Log final e partidas com IA. |
| `docs/diagrama-classes-fase03.puml` | UML atualizado da Fase 03. |
| `aiquerque/minimax.py` | Busca Minimax e métricas. |
| `tests/test_minimax.py` | Estados sucessores e decisões estratégicas. |
| `docs/testes-fase03-parte1.txt` | Log da suíte completa da primeira parte. |
| `aiquerque/evaluation.py` | Calcula a diferença de material na perspectiva de uma cor. |
| `docs/` | Documentação, UML e evidências de testes. |
| `docs/definicao-projeto.pdf` | Documento exigido na primeira entrega. |
| `docs/definicao-projeto.docx` | Versão editável do documento. |
| `docs/diagrama-classes.puml` | Fonte textual editável do UML planejado. |
| `docs/diagrama-classes.png` | Visualização do UML, sem precisar instalar PlantUML. |
| `docs/diagrama-classes-fase02.puml` | UML das classes e módulos implementados na Fase 02. |
| `docs/diagrama-classes-fase02.dot` | Fonte Graphviz da visualização atualizada. |
| `docs/diagrama-classes-fase02.png` | Diagrama renderizado da arquitetura implementada. |
| `docs/testes-fase01.txt` | Log da execução interna da estrutura inicial. |
| `docs/testes-etapa02-01.txt` | Evidência da inicialização, dos testes e da promoção na v0.2.1. |
| `docs/testes-etapa02-02.txt` | Evidência dos testes de regressão e dos testes de Move na v0.2.2. |
| `docs/testes-etapa02-03.txt` | Evidências de execução do tabuleiro, testes e cópia. |
| `docs/testes-etapa02-04.txt` | Evidências de execução e testes da movimentação comum. |
| `docs/testes-etapa02-05.txt` | Evidências de execução, capturas e testes de regressão. |
| `docs/testes-etapa02-06.txt` | Evidências da promoção, das damas e dos testes de regressão. |
| `docs/testes-etapa02-07.txt` | Evidências dos testes de jogadores, turnos e regressão. |
| `docs/testes-etapa02-08.txt` | Evidências de vitória, bloqueio, repetição, limite de turnos e regressão. |
| `docs/testes-etapa02-09.txt` | Evidência dos testes de integração e de uma partida completa por entrada padrão. |
| `docs/testes-etapa02-10.txt` | Logs da regressão, execução real do terminal e métricas de 28 partidas reproduzíveis. |
| `docs/testes-etapa03-01.txt` | Logs dos testes de avaliação, regressão e demonstração manual. |
| `tests/` | Testes automatizados separados do código principal. |
| `tests/__init__.py` | Identifica o pacote de testes. |
| `tests/test_startup.py` | Valida versão e mensagem de inicialização. |
| `tests/test_piece.py` | Testa a criação, a validação, o encapsulamento e a promoção das peças. |
| `tests/test_move.py` | Valida a estrutura das jogadas, as coordenadas e a imutabilidade. |
| `tests/test_board.py` | Testa as 64 casas, posicionamento, consultas, contagens, cópias e representação textual. |
| `tests/test_movement.py` | Valida geração e aplicação de deslocamentos comuns. |
| `tests/test_capture.py` | Valida capturas simples, sequências, prioridade, limites e independência das simulações. |
| `tests/test_king.py` | Valida promoção automática, movimentos e capturas das damas. |
| `tests/test_player.py` | Valida abstração, herança, cor e escolha humana. |
| `tests/test_game.py` | Valida composição, polimorfismo, alternância e rejeição de jogadas inválidas. |
| `tests/test_result.py` | Valida resultados, histórico de posições, contagem de turnos sem captura/promoção e bloqueio após encerramento. |
| `tests/test_terminal.py` | Valida a partida interativa, entradas, encerramento e modos de execução. |
| `tests/test_phase02.py` | Valida invariantes em partidas completas e testa o programa em processos independentes. |
| `tests/test_evaluation.py` | Verifica pesos, perspectivas, validações e efeitos de captura e promoção na avaliação. |
| `main.py` | Seleciona a partida interativa ou as demonstrações anteriores. |
| `README.md` | Manual cumulativo do projeto. |
| `requirements.txt` | Dependências externas; atualmente apenas comentários. |
| `.gitignore` | Impede publicar ambiente virtual, caches e arquivos locais. |

## 4. Arquitetura planejada e implementada

![Diagrama de classes planejado](docs/diagrama-classes.png)

O UML da Fase 01 representa a arquitetura planejada. `Piece` e `Move` já estão implementadas; `Board` armazena o estado, compõe e copia peças, gera e aplica deslocamentos, capturas e promoções. Os atributos públicos e a operação `promote()` coincidem com o UML original, que permanece válido. `Move` contém `path` e `captures`, conforme o diagrama. `Player`, `HumanPlayer` e `Game` implementam o contrato de escolha e o controle de turnos previsto no UML. `Game.result()` também está implementado, conforme o diagrama.

| Classe | Responsabilidade |
|---|---|
| `Piece` | Cor, tipo e promoção da peça (implementada). |
| `Move` | Trajeto completo do turno e casas das peças capturadas (implementada). |
| `Board` | Estado das casas, cópia, geração e aplicação de jogadas legais de peças comuns e damas, com promoção automática. |
| `Game` | Controle da vez, validação da cor, contador de turnos, histórico de posições e resultado da partida. |
| `Player` | Classe abstrata com cor e contrato `choose_move(board)`. |
| `HumanPlayer` | Escolhe uma jogada legal por número no terminal. |
| `AIPlayer` | Escolher jogadas aleatórias ou com Minimax e poda (implementada). |
| `Minimax` | Busca competitiva com ou sem poda (implementada). |
| `GameUI` | Interface gráfica, independente do núcleo de regras. |

A composição do tabuleiro e a associação de Game com dois jogadores estão implementadas. HumanPlayer herda Player e implementa `choose_move(board)`. Game aceita qualquer subclasse concreta de Player com a cor correta, permitindo polimorfismo. O UML original permanece como visão planejada da arquitetura; os detalhes atuais estão na seção 5. O módulo funcional `terminal.py` integra `Game` e os jogadores sem adicionar classes ao modelo de regras. A interface de terminal é separada do núcleo, assim como a interface gráfica implementada na Fase 04.

### Arquitetura implementada — Fase 02

![Diagrama da Fase 02](docs/diagrama-classes-fase02.png)

O novo UML registra as seis classes implementadas (`Piece`, `Move`, `Board`, `Player`, `HumanPlayer`, `Game`) e os módulos `main.py` e `terminal.py`, sem incluir classes futuras como se já existissem. O diagrama original da Fase 01 permanece como planejamento. A multiplicidade 0..32 representa a capacidade das casas escuras de Board em cenários artificiais; partidas normais começam com 24 peças. Game mantém referências ao tabuleiro e aos dois jogadores, inclusive quando fornecidos externamente. Os sinais + e - indicam membros públicos e internos por convenção.

A imagem foi renderizada com Graphviz a partir de `docs/diagrama-classes-fase02.dot`; a fonte PlantUML equivalente está em `docs/diagrama-classes-fase02.puml`. Essas ferramentas não são dependências do jogo.

### Extensão da arquitetura — etapa 3.1

O módulo `evaluation.py` contém a função `evaluate(board, color)`, que consulta `Board.cells` e as propriedades públicas de `Piece`. A função não modifica o tabuleiro. `Minimax` utiliza diretamente essa função nos estados não terminais no limite da profundidade. O diagrama da Fase 02 permanece como registro histórico.

```mermaid
flowchart LR
    E["evaluation.py: evaluate(board, color)"] -->|consulta| B[Board]
    B -->|contém| P[Piece]
```

### Arquitetura final — Fase 04

O [UML final](docs/diagrama-classes-final.puml) estende o da Fase 03 com `GameUI` e `MoveSelection`. A interface depende de `Game`, usa `AIPlayer` e delega toda a validação ao núcleo. Os diagramas anteriores permanecem como histórico.

## 5. Explicação do código atual

### `aiquerque/__init__.py`

`__version__ = "1.0.0"` mantém a identificação da versão em um único local. Na Fase 01, o valor era `0.1.0`; na etapa 2.1, `0.2.1`; na etapa 2.2, `0.2.2`; na etapa 2.3, `0.2.3`; na etapa 2.4, `0.2.4`; na etapa 2.5, `0.2.5`; na etapa 2.6, `0.2.6`; na etapa 2.7, `0.2.7`; na etapa 2.8, `0.2.8`; na etapa 2.9, `0.2.9`; na etapa 2.10, `0.2.10`. A docstring explica a finalidade do pacote.

### `main.py`

- `from aiquerque import __version__`: importa a versão, evitando duplicação.
- `from aiquerque.board import Board`: importa a classe do tabuleiro.
- `from aiquerque.move import Move`: importa a representação de uma jogada.
- `from aiquerque.piece import Piece`: cria as peças de um cenário isolado de captura.
- `from aiquerque.game import Game`: importa o controlador dos jogadores e turnos.
- `demo()`: exibe o nome, a versão e a mensagem de sucesso; cria um `Board()`, imprime o tabuleiro, a legenda e a contagem de peças de cada cor. Lista a quantidade de movimentos comuns das brancas, aplica a jogada `(5, 0) → (4, 1)` e imprime o estado resultante. Em seguida, cria um tabuleiro vazio (`scenario`), posiciona uma branca e duas pretas, consulta `legal_moves("white")`, exibe o caminho e as capturas, aplica a sequência e imprime a contagem final. Depois demonstra a promoção branca na linha 0 e o recuo da dama. Depois, cria uma partida Game e executa dois turnos válidos, exibindo a sequência white → black → white e o total de 2 turnos. Por fim, demonstra uma vitória branca pela captura da última peça preta e um empate por repetição após oito turnos. Não recebe parâmetros e retorna `None`.
- `import argparse`: importa o interpretador nativo de opções da linha de comando.
- `from aiquerque.terminal import run_match`: importa o ciclo de partida.
- `main(argv=None)`: cria um `ArgumentParser`, registra a opção `--demo` com `action="store_true"` e interpreta os argumentos com `parse_args(argv)`. Sem argumentos, imprime a versão e chama `run_match()`; com `--demo`, chama `demo()`. O parâmetro opcional `argv` permite testar a seleção do modo sem depender dos argumentos do executor de testes.
- `print(board)`: chama `Board.__str__()` para transformar o objeto em texto.
- `print()`: escreve mensagens no terminal; a f-string insere o valor da versão.
- `if __name__ == "__main__"`: só chama `main()` na execução direta, evitando efeitos colaterais quando os testes importam a função.

### `tests/test_startup.py`

- `unittest`: fornece a classe `TestCase` e as verificações `assertEqual`.
- `StringIO`: cria um fluxo de texto em memória.
- `redirect_stdout`: redireciona temporariamente a saída de `print()`.
- `TestStartup(unittest.TestCase)`: agrupa testes e herda os mecanismos do unittest.
- `test_version()`: compara a versão com `1.0.0`; a expectativa acompanha a versão de cada incremento.
- `test_main_output()`: executa `main(["--demo"])` dentro do redirecionamento e compara a saída completa com todas as linhas esperadas, incluindo o tabuleiro inicial, as contagens, o tabuleiro após o deslocamento e os cenários de captura consecutiva, promoção, alternância de turnos e resultados.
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

A promoção é idempotente: chamar `promote()` novamente não altera uma peça já promovida. A classe não verifica a linha do tabuleiro: esse controle é realizado por `Board.apply_move()` desde a etapa 2.6. Os sublinhados indicam uso interno por convenção em Python; as propriedades protegem a interface pública, não tornam os atributos internos inacessíveis.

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

O construtor aceita tuplas, não listas. Uma tupla com uma única coordenada capturada exige vírgula final: `((4, 1),)`. A comparação gerada por `dataclass` permite comparar duas jogadas pelo conteúdo, mesmo que sejam objetos diferentes. Isso permite conferir se uma jogada está entre as alternativas legais de `Board`.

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

A classe valida a representação, não a legalidade completa. Uma jogada com coordenadas dentro dos limites ainda pode ser proibida (por exemplo, deslocamento horizontal, destino ocupado, peça adversária ausente ou captura obrigatória ignorada). `Board` verifica a legalidade dos deslocamentos e capturas de peças comuns e damas; `Move` não altera o tabuleiro, realiza capturas nem promove peças.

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
| `from .move import Move, Square, _validate_square` | Reutiliza a representação de jogada, o tipo de coordenada e a validação interna do pacote, evitando duplicar as regras de formato e limites. |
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
| `_directions(piece)` | Retorna os sentidos de linha permitidos para a peça. |
| `simple_moves(color)` | Retorna uma lista de deslocamentos comuns das peças e damas da cor solicitada, sem modificar a matriz. |
| `capture_moves(color)` | Lista sequências completas de captura de peças comuns e damas, sem alterar o original. |
| `_capture_sequences(path, captures)` | Explora recursivamente os saltos da mesma peça em cópias independentes. |
| `legal_moves(color)` | Prioriza capturas; se não houver, lista movimentos comuns. |
| `apply_move(move)` | Valida o turno completo, remove as peças capturadas, transfere a instância de `Piece` ao destino final e promove quando aplicável. |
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

`place_piece()` é um método de preparação de cenários: não aplica regras de movimentação, promoção, turnos ou limite de material de uma partida real. O método `apply_move()` aplica deslocamentos, capturas e promoção automática. `simple_moves()` lista deslocamentos sem verificar captura obrigatória; `legal_moves()` integra a prioridade de captura e é a consulta apropriada para o turno. A arquitetura original continua válida como planejamento.

### `tests/test_board.py`

`TestBoard(unittest.TestCase)` contém 18 testes independentes. `assertEqual` compara valores, `assertIs` e `assertIsNot` comparam identidades, `assertIsNone` verifica casas vazias, `assertIsInstance` verifica tipos, `assertTrue`/`assertFalse` verificam condições e `assertRaises` verifica erros esperados. `subTest` identifica entradas ou casas específicas nos laços. `all` verifica se todas as condições são verdadeiras; `sum` conta casas vazias e `id` identifica instâncias. Os cenários são descritos na seção 9.

### Movimentação comum — métodos de `Board` (introduzidos na etapa 2.4)

O método `simple_moves(color)` separa a geração de opções da aplicação de uma jogada. Na etapa 2.4, um movimento comum exigia uma peça não promovida, deslocamento diagonal de uma casa para frente, coordenadas dentro do tabuleiro e destino vazio. Na etapa 2.6, o mesmo método passa a aceitar damas, com deslocamento em ambas as direções.

| Elemento | Explicação |
|---|---|
| `moves: list[Move] = []` | Lista que recebe as alternativas encontradas. |
| `for direction in self._directions(piece)` | Percorre os sentidos permitidos: brancas comuns sobem; pretas comuns descem; damas fazem ambos. |
| `for row in range(8)` / `for col in range(8)` | Percorrem as 64 casas. |
| `piece is None or piece.color != color` | Ignora casas vazias e peças da outra cor; as damas da cor solicitada são analisadas normalmente. |
| `continue` | Passa à próxima repetição, evitando processar uma casa ou alternativa inválida. |
| `for col_step in (-1, 1)` | Experimenta as diagonais esquerda e direita. |
| `new_row = row + direction` / `new_col = col + col_step` | Calculam as coordenadas de chegada. |
| `0 <= new_row < 8 and 0 <= new_col < 8` | Impede índices inválidos, inclusive negativos, antes de acessar a matriz. |
| `self._cells[new_row][new_col] is None` | Exige que o destino esteja vazio. |
| `moves.append(Move(((row, col), (new_row, new_col))))` | Representa a opção de deslocamento por um objeto Move, sem capturas. |
| `return moves` | Devolve todas as alternativas comuns da cor; a posição não é modificada. |
| `apply_move(move)` | Recebe um objeto Move e retorna `None` quando a jogada é aplicada. |
| `isinstance(move, Move)` | Rejeita objetos inválidos. Na etapa 2.4, `move.captures` também era rejeitado; a etapa 2.5 passou a validar capturas. |
| `origin, destination = move.path[0], move.path[-1]` | Obtém a primeira e a última coordenada, inclusive em trajetos com vários saltos. |
| `self.get_piece(origin)` | Obtém a peça de origem; se estiver vazia, lança `ValueError`. |
| `move not in self.legal_moves(piece.color)` | Reutiliza a lista de opções legais da cor da peça; a igualdade por conteúdo de Move valida o trajeto e as capturas. Na etapa 2.4, a consulta era `simple_moves()`. |
| `self._cells[row][col] = None` | Libera a origem somente depois de validar a jogada. |
| `self._cells[new_row][new_col] = piece` | Coloca a mesma instância da peça no destino, preservando a cor; a promoção pode alterar o tipo no final do turno. |

Essa separação evita repetir as condições de movimento em dois métodos. A geração percorre 64 casas e verifica até duas alternativas para cada peça comum e quatro para cada dama; não altera o tabuleiro. Uma jogada inválida lança `ValueError` antes de qualquer alteração. O método `apply_move()` não controla qual jogador está na vez: essa responsabilidade pertence à classe `Game`.

Exemplo de utilização:

```python
from aiquerque.board import Board
from aiquerque.move import Move

board = Board()
print(len(board.simple_moves("white")))  # 7
print(len(board.simple_moves("black")))  # 7
board.apply_move(Move(((5, 0), (4, 1))))
print(board.get_piece((5, 0)))  # None
print(board.get_piece((4, 1)).color)  # white
```

### `tests/test_movement.py`

`TestMovement(unittest.TestCase)` reúne 18 testes da geração e aplicação dos deslocamentos. Na v0.2.5, `test_reject_capture` passa a verificar uma captura com casa intermediária incorreta, preservando o teste de rejeição de jogadas inválidas. `set(moves)` compara conjuntos de alternativas sem depender da ordem; `assertIs` verifica se o mesmo objeto foi transferido; `assertIsNone` e `assertIsNotNone` verificam ocupação; `assertRaises` testa entradas inválidas. `subTest` identifica a cor ou o destino avaliado. Os cenários estão detalhados na seção 9.

### Capturas simples e consecutivas — métodos de `Board` (etapa 2.5)

Uma captura de peça comum exige uma peça adversária na diagonal imediatamente à frente e uma casa vazia duas posições adiante. A busca das sequências usa recursão: um método chama a si mesmo em um estado menor, até não haver novos saltos. Cada chamada trabalha com uma cópia independente do tabuleiro, para que as alternativas não interfiram entre si.

| Elemento | Explicação |
|---|---|
| `capture_moves(color)` | Valida a cor, percorre as 64 casas e inicia a exploração de cada peça daquela cor. |
| `moves.extend(...)` | Acrescenta todas as jogadas encontradas para cada peça à lista geral. |
| `_capture_sequences(path, captures)` | Método interno que busca as continuações da mesma peça no tabuleiro simulado. |
| `path[-1]` | Recupera a posição atual, ou seja, a última chegada do trajeto. |
| `for direction in self._directions(piece)` | Define os sentidos de captura permitidos, incluindo recuo das damas. |
| `middle = (row + direction, col + col_step)` | Calcula a casa intermediária, que deve conter uma peça adversária. |
| `destination = (row + 2 * direction, col + 2 * col_step)` | Calcula o destino do salto, duas casas adiante. |
| `0 <= new_row < 8 and 0 <= new_col < 8` | Garante que o destino e, por consequência, a casa intermediária estejam dentro da matriz. |
| `enemy is None or enemy.color == piece.color` | Descarta saltos sem adversário ou sobre uma peça aliada. |
| `self.get_piece(destination) is not None` | Descarta saltos cujo destino está ocupado. |
| `clone = self.copy()` | Cria um tabuleiro independente para cada alternativa de captura. |
| `clone._cells[row][col] = None` | Libera a origem no estado simulado. |
| `clone._cells[mid_row][mid_col] = None` | Remove a peça adversária apenas na cópia. |
| `clone._cells[new_row][new_col] = moving_piece` | Transfere a peça da cópia para a chegada do salto. |
| `path + (destination,)` / `captures + (middle,)` | Cria novas tuplas com o trajeto e as capturas acumuladas. |
| `clone._capture_sequences(...)` | Procura recursivamente novas capturas pela mesma peça após o salto. |
| `if not sequences and captures` | Caso-base: encerra o turno quando não há continuidade e existe ao menos uma captura. |
| `return [Move(path, captures)]` | Registra uma sequência completa; prefixos que ainda podem continuar não são aceitos. |
| `legal_moves(color)` | Retorna todas as capturas completas quando houver alguma; caso contrário, retorna `simple_moves(color)`. |
| `move not in self.legal_moves(piece.color)` | Valida a jogada inteira antes de alterar o tabuleiro real. |
| `for captured_row, captured_col in move.captures` | Remove todas as peças adversárias do turno validado. |
| `self._cells[new_row][new_col] = piece` | Coloca a mesma instância original no destino final. |

**Fluxo:** gerar saltos possíveis → copiar o tabuleiro → simular um salto → procurar novas capturas na cópia → registrar apenas sequências completas → escolher uma jogada legal → aplicá-la ao original.

A recursão termina porque cada salto remove uma peça adversária; com peças comuns, a linha também avança sempre em uma direção. A variante não exige captura máxima: se duas sequências completas tiverem comprimentos diferentes, ambas são legais. A obrigatoriedade vale para toda a cor, e a continuação de um turno vale para a mesma peça. Ao chegar à última linha, uma peça comum não tem novos saltos para frente; desde a etapa 2.6, a promoção automática acontece depois de aplicar a sequência completa. Uma dama já promovida pode continuar saltando ao alcançar uma borda, se houver outra captura. A geração de capturas tem custo dependente da quantidade de ramificações e usa cópias de 64 casas, solução escolhida pela simplicidade e isolamento dos estados.

Exemplo de utilização:

```python
from aiquerque.board import Board
from aiquerque.piece import Piece

board = Board(setup=False)
board.place_piece((5, 0), Piece("white"))
board.place_piece((4, 1), Piece("black"))
board.place_piece((2, 3), Piece("black"))
move = board.legal_moves("white")[0]
print(move.path)       # ((5, 0), (3, 2), (1, 4))
print(move.captures)   # ((4, 1), (2, 3))
board.apply_move(move)
print(board.count_pieces("black"))  # 0
```

### `tests/test_capture.py`

`make_board(*pieces)` é uma função auxiliar que monta cenários vazios a partir de pares `(coordenada, cor)`; `*pieces` recebe uma quantidade variável de argumentos. `TestCapture(unittest.TestCase)` reúne 24 testes independentes. `assertEqual` verifica as sequências e contagens; `set()` permite comparar alternativas sem depender da ordem; `assertIs` verifica a identidade da peça transferida; `assertIn` verifica a presença de um movimento; `assertRaises` confirma que jogadas inválidas são rejeitadas. `subTest` identifica variantes de uma mesma regra. Os cenários estão detalhados na seção 9.

### Promoção e movimentação das damas — métodos de `Board` (etapa 2.6)

A classe `Piece` conserva a cor e o estado `is_king`. O tabuleiro decide quando promover e quais direções podem ser utilizadas. Não há uma nova classe de peça nem duplicação da lógica de captura.

| Elemento | Explicação |
|---|---|
| `@staticmethod` | Define um método que não utiliza `self`, pois consulta somente a peça recebida. |
| `_directions(piece: Piece) -> tuple[int, ...]` | Retorna uma tupla de incrementos de linha; o comprimento depende do tipo da peça. |
| `if piece.is_king: return (-1, 1)` | Damas podem subir ou descer. |
| `return (-1,) if piece.color == "white" else (1,)` | Peças comuns avançam em um único sentido. A vírgula cria uma tupla de um elemento. |
| `for direction in self._directions(piece)` | Reutiliza os sentidos tanto em `simple_moves()` quanto em `_capture_sequences()`. |
| `for col_step in (-1, 1)` | Combina cada sentido de linha com as duas colunas diagonais. |
| `promotion_row = 0 if piece.color == "white" else 7` | Seleciona a linha final da cor. |
| `if not piece.is_king and new_row == promotion_row` | Promove apenas a peça comum que chegou à sua linha final. |
| `piece.promote()` | Altera o estado da mesma instância ao final de `apply_move()`, após validar a jogada. |

A consulta de capturas não promove a peça durante os saltos simulados. Se uma peça comum chega à última linha, não existem mais saltos para frente e a recursão termina. A promoção só ocorre ao executar o turno. Uma dama já promovida, por outro lado, pode continuar capturando após chegar à borda, mudar de direção e retornar à origem. Como cada salto remove um adversário na cópia, nenhuma peça adversária é capturada duas vezes e a recursão termina. A aplicação libera a origem antes de posicionar a peça no destino, inclusive quando o destino final coincide com a origem.

Exemplo de promoção e recuo:

```python
from aiquerque.board import Board
from aiquerque.move import Move
from aiquerque.piece import Piece

board = Board(setup=False)
board.place_piece((1, 2), Piece("white"))
board.apply_move(Move(((1, 2), (0, 3))))
print(board.get_piece((0, 3)).is_king)  # True
board.apply_move(Move(((0, 3), (1, 2))))
print(board.get_piece((1, 2)).is_king)  # True
```

O exemplo executa duas jogadas da mesma cor para demonstrar o modelo isolado; não representa turnos consecutivos de uma partida. `demo()` demonstra esse cenário em um tabuleiro separado, após os exemplos anteriores. O UML planejado mantém as mesmas classes e os contratos públicos de `Board` e `Piece`.

### `tests/test_king.py`

`make_board(*pieces)` cria cenários vazios a partir de triplas `(casa, cor, is_king)`. `TestKing` reúne 21 testes independentes. `subTest` verifica as duas cores dentro do mesmo cenário; `assertIs` verifica a identidade da peça; `assertEqual` compara conjuntos de alternativas e contagens; `assertNotIn` confirma a ausência de alternativas ilegais; `assertRaises` confirma a rejeição de jogadas inválidas. Os testes de regressão das etapas 2.4 e 2.5 mantêm seus nomes e passam a verificar as novas regras: `test_king_movement_scope`, `test_king_capture_scope` e `test_last_row_ends_capture`.

### `aiquerque/player.py` — classes `Player` e `HumanPlayer`

O contrato comum de um jogador é possuir uma cor e escolher uma jogada. A seleção não modifica o tabuleiro; o controlador `Game` executa a opção escolhida. A classe humana lista as jogadas legais numeradas no terminal.

| Elemento | Explicação |
|---|---|
| `from abc import ABC, abstractmethod` | Importa recursos nativos de abstração. |
| `class Player(ABC)` | Define uma classe abstrata; não é possível instanciá-la enquanto `choose_move()` não tiver implementação concreta. |
| `__init__(color)` / `_color` | Valida e armazena a cor `white` ou `black`. |
| `@property color` | Retorna a cor, sem setter público. |
| `@abstractmethod` | Exige que subclasses concretas implementem `choose_move(board)`. |
| `choose_move(board) -> Move \| None` | Contrato de escolha de uma jogada legal; retorna `None` se não há alternativas ou se a sessão é interrompida voluntariamente. |
| `class HumanPlayer(Player)` | Herda o construtor e a propriedade `color`; redefine a escolha para ler o terminal. |
| `board.legal_moves(self.color)` | Consulta alternativas da cor, respeitando a captura obrigatória. |
| `if not moves: return None` | Evita pedir entrada se não há opções. |
| `enumerate(moves, start=1)` | Numera as alternativas a partir de 1; cada opção mostra o caminho e as capturas. |
| `while True` | Repete a leitura até a pessoa informar uma opção válida. |
| `input(...).strip()` | Lê texto e remove espaços das extremidades. |
| `answer.lower() == "q"` | Aceita q ou Q para sair, retornando `None` sem jogar. |
| `int(answer)` | Tenta converter a entrada em inteiro. |
| `try` / `except ValueError` / `continue` | Trata texto inválido e reinicia a leitura. |
| `1 <= choice <= len(moves)` | Impede que zero, negativos e índices acima do limite sejam usados. |
| `moves[choice - 1]` | Converte a numeração humana (base 1) para o índice Python (base 0). |

`HumanPlayer` não chama `apply_move()`; escolher e executar são responsabilidades distintas. A leitura por `input()` permite selecionar uma jogada no terminal. A etapa 2.9 acrescenta a opção `q`; os testes da etapa 2.7 continuam válidos.

### `aiquerque/game.py` — classe `Game`

| Elemento | Explicação |
|---|---|
| `__init__(white=None, black=None, board=None)` | Aceita jogadores concretos e um tabuleiro opcional; cria dois HumanPlayer e Board inicial quando omitidos. |
| `isinstance(..., Player)` | Aceita subclasses concretas do contrato, não apenas HumanPlayer. Valida também a cor de cada posição. |
| `_board` | Guarda o tabuleiro da partida. Se um Board for fornecido, usa a mesma instância. |
| `_players` | Tupla contendo o jogador branco no índice 0 e o preto no índice 1. |
| `_current_index` | Índice do jogador da vez; começa em zero. |
| `_turn_count` | Número de turnos completos executados, inicialmente zero. |
| `board` | Propriedade que retorna o tabuleiro; permite consultar suas peças e exibi-lo. O objeto Board é mutável. |
| `current_player` | Retorna o objeto Player da vez, permitindo consultar sua cor e estratégia. |
| `turn_count` | Propriedade de leitura que retorna a contagem de turnos válidos. |
| `legal_moves()` | Delega ao Board a consulta de jogadas legais da cor atual; retorna lista vazia se a partida terminou. |
| `play_turn(move)` | Valida o tipo Move, se a partida está em andamento e a cor da peça na origem; delega a execução a Board; atualiza contadores, alterna a vez e registra a posição somente após sucesso. |
| `1 - self._current_index` | Alterna 0 para 1 e 1 para 0. |
| `self._turn_count += 1` | Incrementa a quantidade de turnos completos. Uma captura múltipla é uma única jogada. |

Se a origem estiver vazia, a peça for da outra cor ou Board rejeitar a jogada, uma exceção `ValueError` é lançada antes da alternância. As regras de geometria, promoção e captura permanecem concentradas em Board. A interface pública de Game deve ser usada para executar turnos, pois modificar diretamente `game.board` não altera o contador, o jogador atual nem o histórico de posições. Configure cenários personalizados antes de criar Game; durante a partida, use `play_turn()` para manter todos os dados sincronizados.

Exemplo de alternância:

```python
from aiquerque.game import Game
from aiquerque.move import Move

game = Game()
print(game.current_player.color)  # white
game.play_turn(Move(((5, 0), (4, 1))))
print(game.current_player.color)  # black
game.play_turn(Move(((2, 1), (3, 0))))
print(game.current_player.color)  # white
print(game.turn_count)  # 2
```

Exemplo de escolha humana isolada:

```python
from aiquerque.game import Game

game = Game()
move = game.current_player.choose_move(game.board)
if move is not None:
    game.play_turn(move)
```

Abstração: Player define o contrato comum. Herança: HumanPlayer especializa Player. Polimorfismo: Game aceita diferentes implementações do mesmo contrato, como a classe de teste FirstMovePlayer. Encapsulamento: as propriedades permitem ler o jogador da vez e a contagem, sem setter público. A composição/associação conecta Game ao Board e aos dois jogadores.

### `tests/test_player.py` e `tests/test_game.py`

`TestPlayer` reúne 10 testes. `unittest.mock.patch` substitui temporariamente `input()` por entradas simuladas; `return_value` define uma resposta e `side_effect` fornece uma sequência de respostas. `redirect_stdout` e `StringIO` capturam as mensagens para conferência. `TestGame` reúne 19 testes, incluindo `FirstMovePlayer`, uma subclasse de teste que retorna a primeira opção disponível. Essa classe demonstra polimorfismo, não constitui inteligência artificial. O auxiliar `assert_rejected_without_change` compara a representação textual do tabuleiro, a identidade do jogador e o contador antes e depois de uma jogada inválida. Os cenários individuais constam na seção 9.

### `aiquerque/game.py` — resultados e histórico (etapa 2.8)

`result()` retorna `None` enquanto a partida está em andamento, `"white"` ou `"black"` para a cor vencedora e `"draw"` para empate. Uma derrota é representada pela vitória da outra cor. Não há dependências adicionais.

| Elemento | Explicação |
|---|---|
| `_quiet_turns` | Contador de turnos individuais consecutivos sem captura ou promoção, inicialmente zero. |
| `quiet_turns` | Propriedade de leitura do contador. |
| `_position_counts` | Dicionário que associa uma chave de posição à sua quantidade de ocorrências; começa com a posição inicial registrada uma vez. |
| `_position_key()` | Retorna `(cor_da_vez, matriz_em_tuplas)`; cada casa é `None` ou `(piece.color, piece.is_king)`. A chave guarda valores imutáveis, não referências a objetos Piece. |
| `tuple(...)` | Transforma as linhas e a matriz em tuplas, permitindo que o estado seja utilizado como chave de um dicionário. |
| `result()` | Verifica material de ambas as cores, bloqueio da cor da vez, terceira ocorrência e limite de 40 turnos, nessa ordem. |
| `dict.get(key, 0)` | Retorna a contagem existente ou zero caso a chave não esteja cadastrada. |
| `was_king = piece.is_king` | Guarda o estado da peça antes de Board aplicar a jogada; Board transfere a mesma instância e pode promovê-la. |
| `move.captures or (not was_king and piece.is_king)` | Identifica uma captura ou promoção real; reinicia o contador. Caso contrário, incrementa um turno, inclusive quando uma dama já promovida se movimenta. |
| `self._position_counts[key] = self._position_counts.get(key, 0) + 1` | Registra o estado somente após a execução válida e a troca da vez. |
| `legal_moves()` / `play_turn()` | A consulta retorna lista vazia quando o jogo termina; a execução lança `ValueError` antes de alterar o estado. |

A posição inicial conta como a primeira ocorrência, e a terceira ocorrência encerra o jogo. Uma posição inclui o jogador da vez, a cor e o tipo de cada peça, não apenas a quantidade de peças. Consultas não registram ocorrências. Uma sequência de vários saltos é um único turno; o limite de 40 conta jogadas individuais, não pares de jogadas. Vitória tem prioridade sobre empate. Um tabuleiro artificial sem peças de nenhuma cor é tratado como derrota do jogador da vez; esse estado não ocorre em partidas normais.

Exemplo de vitória por captura:

```python
from aiquerque.board import Board
from aiquerque.game import Game
from aiquerque.piece import Piece

board = Board(setup=False)
board.place_piece((5, 0), Piece("white"))
board.place_piece((4, 1), Piece("black"))
game = Game(board=board)
print(game.result())  # None
game.play_turn(game.legal_moves()[0])
print(game.result())  # white
print(game.legal_moves())  # []
```

O resultado é calculado ao consultar o estado, sem alterar o histórico. O método usa `Board.legal_moves()` diretamente para não criar dependência circular entre `Game.result()` e `Game.legal_moves()`. O custo da chave de posição é fixo em 64 casas; o dicionário armazena as posições distintas visitadas. Na futura busca da IA, os dados de repetição e o contador deverão acompanhar o estado simulado para representar corretamente os empates.

### `tests/test_result.py`

`make_game(*pieces)` monta cenários personalizados antes de criar a partida. `distant_kings()` cria duas damas afastadas e `play_cycle(game)` executa quatro turnos reais que restauram a posição inicial. `TestResult` reúne 26 testes independentes. `assertIsNone` verifica partida em andamento; `assertEqual` e `assertNotEqual` comparam resultados, chaves e contadores; `assertRaisesRegex` verifica exceção e mensagem; `dict.copy()` preserva uma fotografia das contagens para verificar que jogadas rejeitadas não alteram o histórico. Os testes de chave e prioridade isolam condições internas; os testes de repetição e de 40 turnos utilizam jogadas reais por `play_turn()`.

### `aiquerque/terminal.py` — ciclo de partida (etapa 2.9)

O módulo implementa `run_match(game: Game | None = None) -> str | None`, uma função de integração que reutiliza as classes existentes, sem duplicar regras. Quando não recebe uma partida, cria `Game()` com dois jogadores humanos e 24 peças. O parâmetro `game` permite fornecer cenários menores para testes.

| Elemento | Explicação |
|---|---|
| `from .game import Game` | Importa o controlador das regras, dos jogadores, dos turnos e do resultado. |
| `if game is None: game = Game()` | Cria uma partida independente quando nenhum objeto foi fornecido. |
| `while True` | Repete a exibição e a execução até vitória, empate ou interrupção. |
| `print(game.board)` | Usa `Board.__str__()` para mostrar a matriz com coordenadas. |
| `game.board.count_pieces(color)` | Exibe a quantidade de peças de cada cor. |
| `game.turn_count` / `game.quiet_turns` | Exibe turnos completos e o contador de empate sem captura ou promoção. |
| `result = game.result()` | Consulta as condições de encerramento antes de solicitar uma nova jogada. |
| `if result is not None` | Mostra vitória ou empate e encerra a função retornando `white`, `black` ou `draw`. |
| `player = game.current_player` | Obtém o objeto do jogador da vez, independentemente da sua estratégia. |
| `any(move.captures for move in game.legal_moves())` | Detecta se a lista legal contém captura e exibe o aviso de obrigatoriedade. |
| `player.choose_move(game.board)` | Solicita a escolha numerada; o jogador não modifica o tabuleiro. |
| `except (KeyboardInterrupt, EOFError)` | Encerra a sessão sem traceback se houver Ctrl+C durante a escolha ou fim de entrada. |
| `if move is None: return None` | Encerra a sessão voluntariamente, sem registrar derrota ou empate. |
| `game.play_turn(move)` | Valida a jogada completa, executa as regras de Board, registra o histórico e alterna a vez. |

O resultado é verificado antes de cada escolha, portanto a posição final é exibida e nenhum jogador recebe opções após o término. Capturas múltiplas continuam sendo um único turno. A escolha inválida é tratada no laço de leitura de `HumanPlayer` e não modifica o estado. `q` encerra a sessão sem atribuir resultado esportivo; para começar outra partida, execute o programa novamente. O estado fica em memória, sem gravação de partidas. Nenhuma dependência externa foi adicionada.

### `tests/test_terminal.py`

`make_game(*pieces)` monta cenários personalizados a partir de triplas `(casa, cor, is_king)`. `TestTerminal(unittest.TestCase)` reúne 15 testes. `run_input(game, answers)` utiliza `patch("builtins.input", side_effect=answers)`, `StringIO` e `redirect_stdout` para simular escolhas, guardar a saída e contar quantas leituras foram solicitadas. `assertIn` verifica mensagens, `assertEqual` compara o estado real, `assertIsNone` valida interrupções e `assert_not_called`/`assert_called_once_with` verificam o despacho do modo de execução. O teste de partida completa escolhe sempre a primeira alternativa a partir das 24 peças iniciais, sem substituir as regras de Game ou Board. Os cenários estão na seção 9.

### `tests/test_phase02.py` — validação integrada (etapa 2.10)

O módulo não altera as regras nem implementa inteligência artificial. Ele executa partidas com escolhas de primeira, última ou alternativa sorteada e verifica propriedades que precisam permanecer verdadeiras a cada turno.

| Elemento | Explicação |
|---|---|
| `random.Random(seed)` | Gerador local com semente explícita para reproduzir as escolhas. |
| `simulate_match(test, white_mode, black_mode, seed)` | Cria Game, escolhe alternativas legais, verifica invariantes e retorna um dicionário com resultado, turnos, capturas, promoções e material final. |
| `seen` | Dicionário independente de ocorrências, usando o texto do tabuleiro e a cor da vez como chave. |
| `quiet`, `captures`, `promotions` | Contadores independentes de turnos sem progresso, peças capturadas e promoções. |
| `clone = game.board.copy()` | Simula a mesma jogada sem alterar a partida original e compara os estados resultantes. |
| `id(cell)` / `set()` | Confere que nenhuma instância ocupa duas casas e que não há capturas duplicadas. |
| `range(1200)` | Limite de segurança para o teste detectar eventual não encerramento; não modifica as regras de Game. |
| `TestPhase02` / `subTest` | Agrupa seis testes e identifica a combinação ou semente em caso de falha. |
| `run_cli(args, answers)` | Executa main.py em outro processo usando o mesmo Python (`sys.executable`), com entradas e saídas capturadas, diretório definido por `Path` e limite de 15 segundos. |
| `subprocess.run()` | Retorna código de saída, stdout e stderr, permitindo verificar a execução real, além das chamadas diretas às classes. |

A comparação de estados e contadores verifica integração, não prova formalmente que todos os estados possíveis do jogo foram explorados. Os testes específicos das etapas anteriores continuam responsáveis pela cobertura das regras individuais.

### `aiquerque/evaluation.py` — função de avaliação (etapa 3.1)

A função heurística mede a diferença de material de um tabuleiro, sem escolher jogadas e sem verificar resultados terminais. Uma peça comum vale 1 e uma dama vale 3 pontos no total. O valor é calculado da perspectiva da cor recebida, que não precisa ser a cor da vez. A futura busca manterá fixa a perspectiva da IA durante a exploração da árvore.

| Elemento | Explicação |
|---|---|
| `from .board import Board` | Importa o modelo do tabuleiro para a anotação de tipo e validação. |
| `MAN_VALUE = 1` | Peso de uma peça comum. Nome em maiúsculas por convenção de constante em Python. |
| `KING_VALUE = 3` | Peso de uma dama, não um bônus de três pontos. |
| `evaluate(board: Board, color: str) -> int` | Recebe o tabuleiro e a perspectiva (`white` ou `black`); devolve a diferença inteira de material. |
| `isinstance(board, Board)` | Valida se o objeto é um tabuleiro. |
| `color not in ("white", "black")` | Rejeita perspectivas inválidas com `ValueError`. |
| `score = 0` | Inicia a diferença de material em zero. |
| `for row in board.cells` / `for piece in row` | Percorre as 64 casas através da interface pública, sem acessar `_cells`. |
| `if piece is None: continue` | Ignora casas vazias. |
| `KING_VALUE if piece.is_king else MAN_VALUE` | Seleciona o peso conforme o tipo da peça. |
| `score += value` / `score -= value` | Soma o material próprio e subtrai o adversário. |
| `return score` | Devolve a pontuação calculada, sem alterar o tabuleiro. |

Fórmula: E(c) = (P_c + 3D_c) - (P_adversário + 3D_adversário), sendo P o número de peças comuns e D o número de damas. Inverter a perspectiva inverte o sinal: `evaluate(board, "white") == -evaluate(board, "black")`. O custo é O(n) para n casas; no tabuleiro fixo são 64 casas. A visão em tuplas de `Board.cells` também ocupa espaço proporcional ao número de casas; não são copiadas as instâncias de Piece.

Exemplo:

```python
from aiquerque.board import Board
from aiquerque.piece import Piece
from aiquerque.evaluation import evaluate

board = Board(setup=False)
board.place_piece((5, 0), Piece("white"))
board.place_piece((5, 2), Piece("white"))
board.place_piece((7, 0), Piece("white", True))
board.place_piece((0, 7), Piece("black", True))
print(evaluate(board, "white"))  # 2
print(evaluate(board, "black"))  # -2
```

Uma captura de peça comum aumenta a avaliação de quem captura em 1; capturar uma dama aumenta em 3. A promoção aumenta em 2 (de 1 para 3). Uma movimentação sem captura ou promoção não altera o material. A avaliação não considera mobilidade, posição, ameaças, histórico ou jogador da vez. Zero significa equilíbrio material, não empate. `Game.result()` determina o encerramento; a busca verificará estados terminais separadamente antes de usar esta heurística.

### `tests/test_evaluation.py`

`TestEvaluation` agrupa 15 testes independentes. Os imports `Board`, `Piece`, `Move` e `Game` permitem montar cenários e validar a integração com o núcleo. `evaluate`, `MAN_VALUE` e `KING_VALUE` são os elementos avaliados. `subTest` distingue entradas de teste; `assertEqual`, `assertIs`, `assertFalse` e `assertRaises` verificam pontuação, identidade, estado e exceções esperadas. Os cenários completos estão na seção 9.

### `Game.copy()` e `Game.successor(move)`

`copy()` cria novas peças via `Board.copy()`, preserva o índice da vez, a contagem de turnos, o contador sem progresso e uma cópia do dicionário de repetição. Os jogadores simulados são humanos inertes: a busca nunca chama `input()`. `successor()` aplica a jogada completa somente à cópia usando `play_turn()`. Dessa forma, regras de empate, vitória e captura obrigatória são reutilizadas sem duplicação.

### `aiquerque/minimax.py` — busca competitiva

| Elemento | Responsabilidade |
|---|---|
| `WIN_SCORE = 1000` | Vitória e derrota têm valor superior ao material possível. Empate vale zero. |
| `SearchResult` | Dataclass imutável: `move`, `score`, `nodes` (inclui a raiz). |
| `Minimax(depth)` | Valida profundidade inteira positiva, em turnos completos. |
| `analyze(game)` | Fixa a perspectiva da cor da vez e retorna decisão e métricas. |
| `choose_move(game)` | Retorna somente a jogada, ou None se terminal. |
| `_search(game, depth, color)` | Recursão MAX/MIN; primeiro verifica `result()`, depois o limite de profundidade. |
| `inf`, `-inf` | Valores iniciais para comparar qualquer pontuação real. |

No modo sem poda, a busca percorre todos os sucessores. MAX escolhe o maior valor; MIN, o menor. A perspectiva não muda. Empates entre alternativas preservam a primeira jogada legal. Complexidade de tempo em número de nós: O(b^d), para fator de ramificação b e profundidade d; copiar histórico acrescenta custo por nó. A heurística não considera mobilidade ou posicionamento. Não há treinamento.

```python
from aiquerque.game import Game
from aiquerque.minimax import Minimax
result = Minimax(3).analyze(Game())
print(result.move, result.score, result.nodes)
```

### Poda Alfa-Beta e `AIPlayer` (parte 2)

`Minimax(depth, alpha_beta=False)` permite comparar a busca completa e a otimizada. O método `_search()` recebe `alpha` e `beta`, inicialmente -infinito e +infinito. Em MAX, alfa recebe o maior limite inferior encontrado; em MIN, beta recebe o menor limite superior. Se `alpha >= beta`, as alternativas restantes não podem melhorar a decisão do ancestral e a busca interrompe aquele laço. `SearchResult.cutoffs` conta eventos de corte, não nós omitidos. `nodes` inclui raiz e folhas. A mesma ordem de jogadas e comparação estrita preserva o primeiro movimento ótimo na raiz.

| Elemento | Responsabilidade |
|---|---|
| `AIPlayer(Player)` | Herda o contrato, não pede teclado. |
| `difficulty` | `easy`: aleatória; `normal`: profundidade 3; `hard`: profundidade 5. Normal e difícil usam poda. |
| `_rng` | `random.Random(seed)` isolado por agente; semente facilita reprodução. |
| `_engine` | Minimax com poda ou None no nível fácil. |
| `last_search` | Métricas da última busca, None no fácil ou sem alternativas. |
| `choose_move(board)` | Compatibilidade com o contrato original: análise isolada sem histórico anterior. |
| `choose_turn(game)` | Analisa o estado completo, preservando histórico real e validando a vez. |
| `Player.choose_turn(game)` | Delegação padrão para `choose_move(board)`; humano mantém o comportamento anterior. |
| `Game.players` | Tupla de jogadores para exibir o modo de partida. |
| `Game(starting_color=...)` | Permite analisar tabuleiro isolado de outra perspectiva; partida normal continua iniciando com brancas. |
| `benchmark.compare(game, depth)` | Executa ambos os algoritmos e verifica equivalência de pontuação e decisão, sem alterar o estado. |
| `perf_counter()` | Cronômetro de alta resolução para medir tempo decorrido. |

A interface usa `choose_turn(game)` e exibe jogadas e métricas da IA. A busca não altera o jogo real; só `play_turn()` executa o movimento escolhido. O argumento `--seed` controla o sorteio no nível fácil; em IA × IA o segundo agente recebe seed+1. O nível difícil pode levar mais tempo dependendo da posição e do hardware; maior profundidade não garante vitória. A avaliação de material não incorpora posicionamento e o algoritmo não usa treinamento.

### `aiquerque/gui.py` — interface gráfica (Fase 04)

![Interface do AIquerque em execução](docs/interface-v1.png)

O módulo utiliza `tkinter` e `ttk` para widgets, `Thread` para executar a busca fora do ciclo de eventos da janela e `Queue`/`Empty` para entregar resultados com segurança ao thread principal. Não instala dependências externas. O jogo continua com as mesmas regras; a interface nunca modifica diretamente a matriz.

| Elemento | Responsabilidade |
|---|---|
| `MODES`, `LEVELS`, `COLORS` | Opções de modo, mapeamento de dificuldades e nomes das cores. |
| `MoveSelection(moves)` | Recebe alternativas legais, conserva uma tupla de jogadas e o prefixo `path`. |
| `origins`, `destinations` | Retornam conjuntos de origens e próximas chegadas válidas. |
| `click(square)` | Estende o caminho ou seleciona outra origem antes do primeiro salto; retorna uma jogada somente quando completa. |
| `make_game(mode, level, human_color)` | Configura jogadores humanos/artificiais; a escolha da cor humana vale apenas em Humano × IA. |
| `GameUI(root, game=None)` | Monta a janela e inicia a partida; `game` opcional permite testar cenários. |
| `CELL`, `MARGIN`, `BG`, `PANEL`, `LIGHT`, `DARK`, `ACCENT` | Dimensões e cores da interface. |
| `mode`, `level`, `human_color`, `status`, `score`, `metrics` | Variáveis Tkinter ligadas aos controles e mensagens. |
| `_generation`, `_busy`, `_closed`, `_queue` | Identificador de partida, estado de busca, encerramento e fila de resultados. |
| `_build()` | Cria Canvas, controles e rótulos. |
| `new_game()`, `_reset(game)` | Iniciam nova partida e invalidam resultados antigos. |
| `_refresh()` | Consulta resultado, alternativas legais, placar e agenda a IA quando necessário. |
| `_draw()` | Desenha casas, peças, damas marcadas com D e chegadas verdes. |
| `_on_click(event)`, `select_square(square)` | Convertem pixels em coordenadas e delegam jogadas completas a `Game.play_turn()`. |
| `_start_ai(generation)` | Copia o estado completo e inicia uma busca em thread auxiliar. |
| `_poll()` | Consulta a fila no thread principal, descarta resultados de partidas antigas e aplica a decisão válida. |
| `close()`, `run_gui()` | Encerram ou iniciam a janela Tkinter. |

A seleção de uma captura múltipla não modifica a partida durante os cliques intermediários. A interface mostra o caminho e só executa `play_turn()` quando a sequência está completa. A IA recebe `Game.copy()`, preservando histórico e evitando modificar a partida real durante a busca. O identificador `_generation` evita que resultados de uma partida reiniciada sejam aplicados à nova. Reiniciar ou fechar invalida a resposta anterior, mas não cancela computacionalmente uma busca já em andamento; a thread é daemon. O resultado da busca apresenta pontuação, nós e eventos de corte, não a quantidade de nós omitidos. O modo fácil não executa Minimax.

`main.py` adiciona o argumento `--gui` e importa a interface apenas quando solicitado. Os modos de terminal e `--demo` permanecem disponíveis.

## 6. Regras do jogo

Variante didática de damas, não uma implementação integral das regras brasileiras oficiais:

- Tabuleiro 8 × 8; 12 peças de cada lado nas casas escuras. Brancas começam.
- Peça comum avança uma casa diagonal; captura por salto de duas casas para frente sobre um adversário, com destino vazio.
- Captura é obrigatória, mas não se exige a sequência com maior número de capturas. Se houver nova captura pela mesma peça, o turno deve continuar.
- Ao atingir a última linha, a peça vira dama e o turno termina, mesmo se houver possibilidade de nova captura.
- Damas se movem uma casa diagonal e capturam por salto de duas casas em qualquer direção.
- O jogador sem peças ou sem movimentos legais perde.
- Empate após três ocorrências do mesmo tabuleiro e jogador da vez (contadas entre turnos completos), ou 40 turnos individuais consecutivos sem captura nem promoção. Vitória tem precedência sobre empate.

A representação e a promoção da peça foram validadas na etapa 2.1; a representação de jogadas foi validada na etapa 2.2; a configuração inicial do tabuleiro foi validada na etapa 2.3. A etapa 2.4 implementa deslocamentos comuns de peças não promovidas. `simple_moves()` lista deslocamentos sem considerar captura obrigatória. A etapa 2.5 acrescenta capturas simples e consecutivas, com prioridade obrigatória em `legal_moves()` e validação em `apply_move()`. A etapa 2.6 integra a promoção automática e os deslocamentos e capturas das damas. A etapa 2.7 implementa o controle de turnos em Game: brancas começam, apenas a cor da vez pode jogar e cada jogada completa válida alterna o jogador. A escolha humana utiliza a lista de jogadas legais do tabuleiro. A etapa 2.8 implementa vitória por ausência de peças ou bloqueio do jogador da vez, empate por três ocorrências da mesma posição ou 40 turnos individuais consecutivos sem captura/promoção, e impede novas jogadas após o encerramento. A etapa 2.9 integra todas essas regras ao ciclo interativo de uma partida humana.

## 7. Inteligência artificial

A parte 1 implementa a função de avaliação por diferença de material (pesos 1 e 3) e o Minimax com profundidade limitada, perspectiva fixa e alternância MAX/MIN. Vitória, derrota e empate terão tratamento terminal próprio; a avaliação material não substitui `Game.result()`. Uma sequência de capturas representa um único turno na árvore de busca. A poda Alfa-Beta foi implementada e comparada com a versão sem poda. O terminal suporta Humano × Humano, Humano × IA e IA × IA.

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
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m tkinter
```

O primeiro comando inicia uma partida Humano × Humano. Escolha os números exibidos (1, 2, etc.) e pressione Enter. Quando uma captura é obrigatória, somente sequências de captura são numeradas. Digite `q` para sair. `--demo` executa os exemplos das versões anteriores sem pedir entrada e termina automaticamente. O último comando deve abrir uma janela de demonstração do Tkinter. Feche-a para retornar ao terminal. Caso o Python não seja encontrado, verifique sua instalação e PATH. Em Linux, use `python3 -m venv .venv` e `.venv/bin/python` (Tkinter pode exigir pacote do sistema).

### Modos com IA (v0.3.2)

```powershell
.\.venv\Scripts\python.exe main.py --mode ai --difficulty normal
.\.venv\Scripts\python.exe main.py --mode ai --difficulty hard --ai-color white
.\.venv\Scripts\python.exe main.py --mode ai-ai --difficulty easy --seed 0
.\.venv\Scripts\python.exe main.py --mode ai-ai --difficulty normal
.\.venv\Scripts\python.exe benchmark.py
```

`main.py` sem opções continua em Humano × Humano. `--demo` mantém a demonstração anterior. A IA padrão joga com as pretas, deixando as brancas ao humano. Digite q durante o turno humano para sair ou Ctrl+C durante a escolha. Na Fase 04, `--gui` abre a interface gráfica sem alterar os modos de terminal.

### Interface gráfica (v1.0.0)

```powershell
.\.venv\Scripts\python.exe -m tkinter
.\.venv\Scripts\python.exe main.py --gui
```

Escolha o modo, a dificuldade e sua cor, depois clique em **Nova partida** para aplicar as opções. Clique na peça e nas chegadas verdes; a sequência completa é aplicada de uma vez. O modo padrão da interface é Humano × IA normal, com o humano de brancas. Sem `--gui`, o programa continua no terminal. A interface requer uma instalação Python com Tcl/Tk e um ambiente gráfico; em Linux pode ser necessário instalar o pacote tkinter da distribuição.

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
.\.venv\Scripts\python.exe main.py --demo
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
.\.venv\Scripts\python.exe main.py --demo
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

**Validação local da etapa 2.3:** concluída.

### Etapa 2.4 — movimentação comum (v0.2.4)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_initial_moves` | Confere exatamente os sete movimentos iniciais de cada cor. |
| `test_white_direction` | Brancas avançam uma linha para cima, nas diagonais disponíveis. |
| `test_black_direction` | Pretas avançam uma linha para baixo, nas diagonais disponíveis. |
| `test_board_edges` | Peças nas bordas não acessam índices inválidos. |
| `test_last_row` | Peças comuns na última linha não geram passos fora do tabuleiro. |
| `test_occupied_destinations` | Destinos ocupados por qualquer cor bloqueiam o deslocamento. |
| `test_empty_board` | Tabuleiro vazio retorna zero opções. |
| `test_invalid_color` | Cor desconhecida lança `ValueError`. |
| `test_generation_preserves_board` | Consultar opções não altera a matriz nem a representação do estado. |
| `test_apply_valid_move` | Move a mesma peça branca e conserva as contagens. |
| `test_apply_black_move` | Move corretamente uma peça preta. |
| `test_reject_invalid_geometry` | Rejeita movimentos horizontais, verticais, para trás, saltos sem captura e origem igual ao destino. |
| `test_reject_occupied_destination` | Não substitui uma peça existente ao rejeitar uma jogada. |
| `test_reject_empty_origin` | Rejeita origem vazia. |
| `test_reject_wrong_type` | Rejeita objetos que não sejam `Move`. |
| `test_reject_capture` | Rejeita capturas nesta versão, sem modificar o estado. |
| `test_king_movement_scope` | Damas não são movimentadas nesta etapa de deslocamentos comuns. |
| `test_copy_move_independent` | Mover uma peça em uma cópia não modifica o original. |

Os 43 testes anteriores foram preservados, com atualização das expectativas de versão e saída em `test_startup.py`.

```powershell
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_movement -v
.\.venv\Scripts\python.exe -m unittest tests.test_movement.TestMovement.test_apply_valid_move -v
```

Resultado interno em Python 3.13.5: **61 testes aprovados, zero falhas** (43 anteriores + 18 novos). A suíte isolada de movimentação passou com 18 testes. Consulte [o log da etapa 2.4](docs/testes-etapa02-04.txt).

A demonstração exibe a posição inicial, sete opções de movimento comum das brancas e a transferência da peça de `(5, 0)` para `(4, 1)`. Trecho da saída:

```text
Movimentos comuns das brancas: 7
Movimento: (5, 0) -> (4, 1)
  0 1 2 3 4 5 6 7
0 . p . p . p . p
1 p . p . p . p .
2 . p . p . p . p
3 . . . . . . . .
4 . b . . . . . .
5 . . b . b . b .
6 . b . b . b . b
7 b . b . b . b .
```

Na v0.2.4, um exemplo de entrada inválida é `board.apply_move(Move(((5, 2), (5, 4))))` em um tabuleiro inicial: deslocamento horizontal, rejeitado com `ValueError: Movimento comum inválido.`. Na v0.2.5, a mensagem passa a ser `Jogada inválida.`. Em ambas, o estado não é alterado.

**Validação local da etapa 2.4:** concluída.

### Etapa 2.5 — capturas simples e consecutivas (v0.2.5)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_white_capture` | Brancas saltam para linhas menores e registram a casa adversária. |
| `test_black_capture` | Pretas saltam para linhas maiores. |
| `test_capture_both_diagonals` | Uma peça pode escolher entre capturas à esquerda e à direita. |
| `test_no_enemy` | Uma casa intermediária vazia não permite saltar. |
| `test_friendly_piece` | Não é permitido capturar uma peça da própria cor. |
| `test_occupied_landing` | A chegada precisa estar vazia, independentemente da cor ocupante. |
| `test_capture_edges` | Saltos fora dos limites não acessam índices negativos ou inexistentes. |
| `test_no_backward_capture` | Peças comuns não capturam para trás nesta variante. |
| `test_apply_single_capture` | Uma captura retira o adversário e transfere a mesma instância. |
| `test_apply_black_capture` | A aplicação de uma captura funciona também para as pretas. |
| `test_multiple_captures` | Dois saltos são gerados e aplicados como um turno único. |
| `test_three_captures` | A recursão não limita a sequência a apenas dois saltos. |
| `test_branching_sequences` | Após um salto, as duas continuações são exploradas separadamente. |
| `test_no_maximum_capture_rule` | Sequências completas de tamanhos diferentes são igualmente legais. |
| `test_mandatory_capture` | Captura de uma peça impede um passo comum de outra peça da cor. |
| `test_reject_incomplete_sequence` | É inválido parar no primeiro salto quando a mesma peça pode continuar. |
| `test_same_piece_continuation` | A existência de outra peça que captura não prolonga o turno atual. |
| `test_wrong_capture_data` | Casas capturadas incorretas ou em ordem errada não alteram o estado. |
| `test_last_row_ends_capture` | Chegar à última linha encerra a sequência; promoção é etapa 2.6. |
| `test_legal_moves_without_capture` | Sem capturas, a geração legal reutiliza os movimentos comuns. |
| `test_generation_preserves_board` | Explorar caminhos alternativos não altera peças nem a matriz real. |
| `test_copy_capture_independent` | Executar uma captura em uma cópia não modifica o tabuleiro original. |
| `test_invalid_color` | Ambas as consultas rejeitam cores desconhecidas. |
| `test_king_capture_scope` | Damas não iniciam capturas nesta versão, mas podem ser capturadas. |

Os 61 testes anteriores continuam na suíte. `test_version` e `test_main_output` acompanham a nova versão e a demonstração; `test_reject_capture` agora rejeita uma captura com coordenada intermediária incorreta, pois capturas válidas passaram a ser aceitas. Os demais testes anteriores foram preservados.

```powershell
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_capture -v
.\.venv\Scripts\python.exe -m unittest tests.test_capture.TestCapture.test_multiple_captures -v
.\.venv\Scripts\python.exe -m unittest tests.test_capture.TestCapture.test_mandatory_capture -v
```

Resultado interno em Python 3.13.5: **85 testes aprovados, zero falhas** (61 anteriores + 24 novos). A suíte isolada de capturas passou com 24 testes. Consulte [o log da etapa 2.5](docs/testes-etapa02-05.txt).

Trecho da saída da demonstração:

```text
Jogadas legais das brancas: 1
Caminho: ((5, 0), (3, 2), (1, 4))
Capturas: ((4, 1), (2, 3))
Tabuleiro apos a captura:
  0 1 2 3 4 5 6 7
0 . . . . . . . .
1 . . . . b . . .
2 . . . . . . . .
3 . . . . . . . .
4 . . . . . . . .
5 . . . . . . . .
6 . . . . . . . .
7 . . . . . . . .
Brancas: 1 | Pretas: 0
```

No cenário de captura dupla, tentar aplicar apenas `Move(((5, 0), (3, 2)), ((4, 1),))` antes de realizar a sequência completa produz `ValueError: Jogada inválida.` O tabuleiro não é alterado.

**Validação local da etapa 2.5:** concluída.

### Etapa 2.6 — promoção e movimentação das damas (v0.2.6)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_white_promotion` | A branca vira dama na linha zero, preservando a instância. |
| `test_black_promotion` | A preta vira dama na linha sete. |
| `test_no_early_promotion` | Avançar sem chegar à última linha conserva a peça comum. |
| `test_white_capture_promotion` | Uma captura branca também pode promover a peça. |
| `test_black_capture_promotion` | Uma captura preta também pode promover a peça. |
| `test_promotion_ends_sequence` | A peça não continua como dama no turno em que foi promovida. |
| `test_multiple_capture_promotion` | A promoção ocorre após todos os saltos de uma peça comum. |
| `test_king_four_directions` | Damas de ambas as cores podem usar as quatro diagonais. |
| `test_king_backward_move` | Uma dama branca recua e mantém seu estado de promoção. |
| `test_king_edges` | No canto, a dama não atravessa as bordas da matriz. |
| `test_king_occupied_destination` | Uma casa ocupada não é destino de movimento comum. |
| `test_king_no_long_slide` | A variante não permite deslizar várias casas vazias. |
| `test_king_backward_capture` | Damas das duas cores podem capturar para trás. |
| `test_king_capture_four_directions` | Uma dama pode iniciar um salto em qualquer diagonal. |
| `test_king_changes_direction` | Uma sequência pode alternar o sentido vertical entre saltos. |
| `test_king_capture_cycle` | Uma dama pode voltar à origem sem recapturar adversários removidos. |
| `test_king_capture_mandatory` | Uma captura de dama impede movimento comum de outra peça. |
| `test_reject_incomplete_king_capture` | Uma dama deve concluir todos os saltos disponíveis da sequência. |
| `test_generation_does_not_promote` | Consultar uma jogada de promoção não altera a peça real. |
| `test_promotion_on_copy` | Promover numa simulação não promove a peça do tabuleiro original. |
| `test_king_crosses_last_row` | Uma dama já promovida pode continuar capturando após chegar à borda. |

Execução completa e isolada:

```powershell
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_king -v
.\.venv\Scripts\python.exe -m unittest tests.test_king.TestKing.test_promotion_ends_sequence -v
.\.venv\Scripts\python.exe -m unittest tests.test_king.TestKing.test_king_capture_cycle -v
```

Resultado interno em Python 3.13.5: **106 testes aprovados, zero falhas** (85 anteriores, com três testes adaptados às novas regras, e 21 novos). A suíte isolada passou com 21 testes. Consulte [o log da etapa 2.6](docs/testes-etapa02-06.txt).

Trecho da demonstração: `Promovida: True`, seguido de `Dama apos recuar:`. O símbolo `B` identifica a dama branca no tabuleiro. A consulta de movimentos mantém o estado original; a aplicação de uma jogada inválida não modifica o tabuleiro.

**Validação local da etapa 2.6:** concluída.

### Etapa 2.7 — jogadores e controle de turnos (v0.2.7)

**TestPlayer — 10 testes**

| Teste | Cenário e resultado esperado |
|---|---|
| `test_abstract_player` | Player não pode ser criado sem implementar choose_move. |
| `test_human_inherits_player` | HumanPlayer respeita o contrato da classe base. |
| `test_colors` | As duas cores são aceitas e preservadas. |
| `test_invalid_color` | O jogador não pode possuir uma cor desconhecida. |
| `test_color_read_only` | A propriedade pública não permite trocar a cor. |
| `test_choose_move` | A segunda opção numerada corresponde ao índice 1 da lista. |
| `test_retry_invalid_input` | Texto, zero e índice acima do limite são rejeitados antes da escolha. |
| `test_no_moves` | Sem alternativas, retorna None sem solicitar entrada. |
| `test_mandatory_capture_choice` | O humano recebe uma sequência completa, respeitando a captura obrigatória. |
| `test_choice_does_not_change_board` | Escolher não executa a jogada; o tabuleiro permanece igual. |

**TestGame — 19 testes**

| Teste | Cenário e resultado esperado |
|---|---|
| `test_initial_state` | Brancas começam, com 24 peças e nenhum turno completo. |
| `test_independent_games` | Partidas padrão não compartilham tabuleiros nem jogadores. |
| `test_custom_board` | Um cenário fornecido é utilizado como tabuleiro da partida. |
| `test_invalid_players` | Rejeita objetos de outro tipo ou jogadores com a cor trocada. |
| `test_invalid_board` | Rejeita um objeto que não represente um tabuleiro. |
| `test_polymorphism` | Game aceita uma implementação diferente do contrato Player. |
| `test_legal_moves_current_color` | A consulta acompanha o jogador da vez após uma jogada. |
| `test_alternating_turns` | Uma jogada branca e uma preta completam dois turnos. |
| `test_reject_opponent_move` | Pretas não podem jogar no primeiro turno, mesmo com jogada legal. |
| `test_reject_same_player_twice` | Brancas não podem jogar novamente antes das pretas. |
| `test_reject_invalid_geometry` | Board rejeita geometria proibida sem passar a vez. |
| `test_reject_empty_origin` | Não se pode jogar a partir de uma casa vazia. |
| `test_reject_invalid_type` | Uma string não substitui o objeto Move. |
| `test_multiple_capture_one_turn` | Dois saltos da mesma peça contam como um único turno. |
| `test_reject_incomplete_capture` | Uma sequência interrompida não muda o estado nem o turno. |
| `test_mandatory_capture` | Game mantém a prioridade das capturas determinada pelo tabuleiro. |
| `test_promotion_passes_turn` | A promoção acontece antes da troca do jogador da vez. |
| `test_no_legal_moves` | Sem alternativas, a consulta retorna lista vazia sem trocar a vez. |
| `test_read_only_properties` | As propriedades públicas não permitem trocar o estado por atribuição. |

Execução completa e isolada:

```powershell
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_player tests.test_game -v
.\.venv\Scripts\python.exe -m unittest tests.test_game.TestGame.test_multiple_capture_one_turn -v
.\.venv\Scripts\python.exe -m unittest tests.test_player.TestPlayer.test_retry_invalid_input -v
```

Resultado interno em Python 3.13.5: **135 testes aprovados, zero falhas** (106 anteriores, com os dois testes de inicialização atualizados para a versão e a demonstração, e 29 novos). As suítes isoladas de Player e Game passaram com 29 testes. Consulte [o log da etapa 2.7](docs/testes-etapa02-07.txt).

Trecho da saída do programa:

```text
Cenario de turnos:
Jogador da vez: white
Jogador da vez: black
Jogador da vez: white
Turnos completos: 2
```

A demonstração principal não solicita entrada; o método `HumanPlayer.choose_move()` pode ser executado separadamente no interpretador e é testado com entradas simuladas. A partida utiliza turnos completos e mantém a vez após uma jogada rejeitada.

### Etapa 2.8 — vitória, derrota e empate (v0.2.8)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_initial_ongoing` | A posição inicial normal não possui vencedor ou empate. |
| `test_white_wins_last_capture` | Capturar a última preta produz vitória branca. |
| `test_black_wins_last_capture` | Depois de um passo branco, a preta captura a última branca. |
| `test_white_no_pieces` | Brancas sem material perdem na posição inicial personalizada. |
| `test_black_no_pieces` | Pretas sem material perdem mesmo antes do primeiro turno. |
| `test_empty_artificial_board` | Caso artificial sem material de ambos: perde a cor da vez. |
| `test_white_blocked` | Peça branca bloqueada perde mesmo sem ter sido capturada. |
| `test_black_blocked_after_turn` | A vitória branca ocorre quando chega a vez da preta bloqueada. |
| `test_initial_position_counted` | A posição de partida é a primeira ocorrência do histórico. |
| `test_second_occurrence_ongoing` | A primeira repetição produz duas ocorrências, não um empate. |
| `test_threefold_repetition` | A terceira ocorrência termina a partida após oito turnos. |
| `test_position_key_includes_turn` | A mesma matriz com outra cor na vez tem outra chave. |
| `test_position_key_includes_king` | Peça comum e dama não representam a mesma posição. |
| `test_position_key_by_content` | Instâncias distintas com conteúdo igual têm a mesma chave. |
| `test_quiet_turn_increment` | Dois deslocamentos sem promoção ou captura somam dois turnos. |
| `test_capture_resets_quiet_turns` | Uma captura depois de um movimento comum zera o contador. |
| `test_promotion_resets_quiet_turns` | Uma promoção sem captura também reinicia a contagem. |
| `test_existing_king_does_not_reset` | Uma dama que retorna à última linha não é promovida de novo. |
| `test_forty_quiet_turns` | Ciclos de 4 e 6 posições evitam a terceira ocorrência antes de 40. |
| `test_win_precedes_draw` | Isola a prioridade: vitória por bloqueio vence os dois limiares. |
| `test_reject_after_win` | Não é permitido jogar após vitória, mesmo se Board aceitar. |
| `test_reject_after_draw` | Após empate, a posição e os contadores permanecem inalterados. |
| `test_invalid_turn_does_not_change_history` | Jogada inválida não altera contadores nem registra ocorrência. |
| `test_queries_do_not_change_history` | Consultar resultado e jogadas não conta como um novo turno. |
| `test_independent_histories` | Cada Game possui seu próprio histórico e contador. |
| `test_quiet_turns_read_only` | O contador é uma propriedade sem setter público. |

O teste anterior `test_promotion_passes_turn` conserva o objetivo original, mas o cenário inclui uma peça preta para que a partida não comece encerrada por ausência de adversários. Os testes de inicialização acompanham a versão e a nova demonstração. As demais suítes foram preservadas.

```powershell
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_result -v
.\.venv\Scripts\python.exe -m unittest tests.test_result.TestResult.test_threefold_repetition -v
.\.venv\Scripts\python.exe -m unittest tests.test_result.TestResult.test_forty_quiet_turns -v
```

Resultado interno em Python 3.13.5: **161 testes aprovados, zero falhas** (135 anteriores + 26 novos). A suíte isolada de resultados passou com 26 testes. Consulte [o log da etapa 2.8](docs/testes-etapa02-08.txt).

Trecho da saída do programa:

```text
Cenario de resultado:
Resultado inicial: None
Vencedor: white
Resultado por repeticao: draw
Turnos sem captura ou promocao: 8
```

O teste de repetição executa dois ciclos de quatro turnos: a posição inicial aparece três vezes no total. O teste do limite de 40 turnos usa ciclos de comprimentos 4 e 6 para as duas damas, mantendo a partida ativa até o 39º turno e evitando a terceira ocorrência antes do 40º. Capturas e promoções zeram o contador, e uma dama já promovida não reinicia a contagem apenas por retornar à última linha.

### Etapa 2.9 — partida funcional pelo terminal (v0.2.9)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_initial_display` | Exibe as 24 peças, a vez branca e as sete opções iniciais. |
| `test_alternating_turns` | Duas escolhas válidas alteram o tabuleiro e alternam os jogadores. |
| `test_invalid_inputs` | Texto, zero e opção fora da lista não contam como turnos. |
| `test_quit` | q interrompe sem resultado esportivo e sem modificar a partida. |
| `test_uppercase_quit` | Q maiúsculo com espaços também encerra. |
| `test_eof` | Fim de entrada encerra normalmente. |
| `test_keyboard_interrupt` | Ctrl+C durante a escolha encerra normalmente. |
| `test_capture_and_white_win` | Última captura exibe vitória e não solicita nova entrada. |
| `test_multiple_capture` | Dois saltos são executados em um turno e removem as duas adversárias. |
| `test_promotion` | A peça promovida é exibida como B e a vez passa às pretas. |
| `test_black_win` | Bloqueio branco inicial exibe vitória preta sem solicitar entrada. |
| `test_threefold_draw` | Oito escolhas numeradas reproduzem a terceira ocorrência e o empate. |
| `test_complete_match_from_initial_board` | Partida completa desde as 24 peças, com escolhas numeradas até o resultado. |
| `test_main_default` | Sem opções, main chama run_match. |
| `test_main_demo` | --demo chama apenas as demonstrações. |

Os 161 testes anteriores foram preservados, com atualização da versão e do argumento `--demo` nos testes de inicialização. Resultado interno (Python 3.13.5): **176 testes aprovados, zero falhas** (161 anteriores + 15 novos). A suíte isolada passou com 15 testes. Consulte [o log da etapa 2.9](docs/testes-etapa02-09.txt).

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_terminal -v
.\.venv\Scripts\python.exe -m unittest tests.test_terminal.TestTerminal.test_complete_match_from_initial_board -v
```

Uma execução adicional do programa como processo independente, alimentando a entrada padrão com a opção `1` repetidamente, encerrou com vitória das pretas em 44 turnos, 0 peças brancas e 8 pretas, código de saída 0 e sem mensagens de erro. Trata-se de uma demonstração determinística da integração, não de uma estratégia inteligente. Para testar manualmente, execute `main.py`, escolha `1` nas duas primeiras vezes, confirme a alternância branca → preta → branca e digite `q`. Para uma partida completa, continue escolhendo opções até o resultado ser exibido.

### Etapa 2.10 — validação completa da Fase 02 (v0.2.10)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_fixed_choice_matches` | Quatro combinações entre escolher a primeira ou a última alternativa legal terminam respeitando os invariantes. |
| `test_seeded_random_matches` | 24 partidas com sementes de 0 a 23 terminam respeitando os invariantes. |
| `test_reproducible_match` | Duas execuções com semente 7 produzem as mesmas métricas. |
| `test_cli_complete_match` | Processo real termina com vitória preta em 44 turnos, 0 brancas e 8 pretas, sem erro. |
| `test_cli_invalid_input_and_quit` | Entradas inválidas e q não executam turno nem atribuem resultado. |
| `test_cli_demo` | Processo real executa --demo sem solicitar entradas. |

Resultado interno (Python 3.13.5): **182 testes aprovados, zero falhas** (176 anteriores + 6 novos). As 28 partidas de referência (4 combinações fixas + 24 sorteadas, sem contar repetições adicionais) apresentaram:

| Métrica | Resultado |
|---|---:|
| Partidas encerradas | 28 |
| Vitórias brancas | 7 |
| Vitórias pretas | 18 |
| Empates | 3 |
| Turnos completos | 2.037 |
| Menor / maior duração | 38 / 141 turnos |
| Peças capturadas | 536 |
| Promoções | 90 |

Essas escolhas servem apenas para exercitar cenários do jogo. As proporções de resultados não medem a força de uma IA nem demonstram vantagem intrínseca de uma cor. As verificações por turno incluem alternância, contagem de material, captura obrigatória, promoção, isolamento de cópias, casas escuras, histórico de repetição e contador sem progresso. Consulte [o log da etapa 2.10](docs/testes-etapa02-10.txt), que inclui os resultados individuais das partidas.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_phase02 -v
.\.venv\Scripts\python.exe -m unittest tests.test_phase02.TestPhase02.test_seeded_random_matches -v
.\.venv\Scripts\python.exe main.py --demo
.\.venv\Scripts\python.exe main.py
```

O núcleo das regras e o terminal foram preservados. A versão atual continua sendo um jogo Humano × Humano, sem Minimax implementado. A validação integrada estabelece uma base de regressão para o desenvolvimento do agente computacional.

### Etapa 3.1 — avaliação heurística (v0.3.1)

| Teste | Cenário e resultado esperado |
|---|---|
| `test_weights` | Pesos 1 e 3. |
| `test_initial_board` | Avaliação zero para ambas as cores. |
| `test_empty_board` | Diferença de material zero. |
| `test_common_piece` | Uma peça comum vale 1. |
| `test_king_value` | Uma dama vale 3. |
| `test_mixed_material` | Material 5 contra 3: +2 e -2. |
| `test_equal_material_different_counts` | Três comuns equivalem materialmente a uma dama. |
| `test_opposite_perspectives` | A inversão da perspectiva inverte o sinal. |
| `test_invalid_color` | Perspectivas inválidas lançam ValueError. |
| `test_invalid_board` | Objetos que não são Board lançam ValueError. |
| `test_evaluation_does_not_mutate` | Avaliações repetidas preservam estado e identidade da peça. |
| `test_simple_move_preserves_score` | Deslocamento sem captura ou promoção preserva a avaliação. |
| `test_capture_king_changes_score` | Captura de dama melhora a pontuação em 3. |
| `test_promotion_changes_score_in_copy` | Promoção na cópia melhora em 2 sem alterar o original. |
| `test_material_is_not_terminal_result` | Avaliação zero pode coexistir com derrota por bloqueio. |

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m unittest tests.test_evaluation -v
.\.venv\Scripts\python.exe -c "from aiquerque.board import Board; from aiquerque.evaluation import evaluate; print(evaluate(Board(), 'white'))"
```

Resultado interno (Python 3.13.5): **197 testes aprovados, zero falhas** (182 anteriores + 15 novos). A suíte isolada passou com 15 testes. A demonstração do tabuleiro inicial retorna 0; o exemplo de material misto retorna 2 e -2. Consulte [o log da etapa 3.1](docs/testes-etapa03-01.txt).

### Parte 1 — estados e Minimax (v0.3.1)

16 testes adicionais em `tests/test_minimax.py`: validação de profundidade e Game, cópia de histórico, isolamento de sucessores, repetição, jogada inválida, árvore inicial, vitória/derrota/empate terminais, captura final, captura múltipla, preferência por capturar dama, antecipação de resposta adversária, perspectiva preta e preservação da partida. **213 testes aprovados** (182 da Fase 02 + 15 de avaliação + 16 novos). Consulte [log completo](docs/testes-fase03-parte1.txt).

### Parte 2 — poda e integração (v0.3.2)

18 novos testes em `tests/test_ai.py`: validação da poda e dificuldade, equivalência em posições inicial, tática, pretas e histórico, redução de nós, contrato Player, aleatoriedade reproduzível, profundidades, validação de vez e cor inicial, tabuleiro isolado, estado terminal, preservação de histórico, Humano × IA, IA × IA completa e opções de CLI. **231 testes aprovados, zero falhas** (213 anteriores + 18 novos), Python 3.13.5.

Benchmark na posição inicial (mesma heurística, ordem e profundidade; uma medição, não média):

| Profundidade | Nós sem poda | Nós com poda | Pontuação de ambos |
|---:|---:|---:|---:|
| 2 | 57 | 21 | 0 |
| 3 | 359 | 81 | 0 |
| 4 | 1828 | 179 | 0 |

Na profundidade 4, a redução foi de aproximadamente 90,2% dos nós. Ambos escolheram ((5, 0), (4, 1)). O tempo depende do ambiente. Uma execução real IA normal × IA normal terminou empatada em 161 turnos; IA fácil × IA fácil (seed 0) terminou com vitória preta em 106 turnos. Esses casos verificam integração, não força competitiva. Consulte [evidências e tempos](docs/testes-fase03-parte2.txt).

### Fase 04 — interface e validação final (v1.0.0)

**247 testes aprovados, zero falhas**, em Python 3.13.5 e Tk 8.6 com display virtual Xvfb (231 anteriores + 16 novos). Nove testes verificam seleção, configurações e CLI; sete testes criam a janela Tkinter e verificam turnos, captura múltipla, resposta IA, reinício com resposta antiga, promoção, IA × IA automática e resultado de empate. Sem display, os sete testes gráficos são marcados como ignorados; a seleção continua testável. A captura de tela foi obtida da janela em execução. A validação no Windows permanece a cargo do ambiente de apresentação, pois o ensaio interno foi Linux.

Benchmark final, posição inicial, mesma profundidade, mesma ordem e avaliação:

| Profundidade | Nós Minimax | Nós Alfa-Beta | Tempo Minimax (s) | Tempo Alfa-Beta (s) |
|---:|---:|---:|---:|---:|
| 2 | 57 | 21 | 0,009364 | 0,004933 |
| 3 | 359 | 81 | 0,067470 | 0,013759 |
| 4 | 1828 | 179 | 0,297395 | 0,065792 |

São medições únicas, dependentes do ambiente; a redução de nós em profundidade 4 é de 90,2%. Consulte [log final](docs/testes-fase04.txt), [slides](docs/apresentacao.pptx) e [roteiro](docs/roteiro-apresentacao.pdf).

## 10. Limitações e histórico cumulativo

| Fase | Data original | Situação |
|---|---|---|
| 01 — Definição e estrutura | 26/11/2026 | Concluída (v0.1.0). |
| 02 — Corpo do sistema | 03/12/2026 | Concluída: Piece (v0.2.1), Move (v0.2.2), Board (v0.2.3), movimentação comum (v0.2.4), capturas simples e consecutivas (v0.2.5), promoção e movimentação das damas (v0.2.6), jogadores e controle de turnos (v0.2.7) resultados da partida (v0.2.8) e partida interativa pelo terminal (v0.2.9); validação integrada e UML implementado (v0.2.10). |
| 03 — Cérebro do sistema | 10/12/2026 | Concluída: parte 1 (v0.3.1), parte 2 (v0.3.2) com poda, agentes, níveis e validação integrada. |
| 04 — Refinamento | A definir | Implementada: interface gráfica, validação final e materiais de apresentação (v1.0.0). |


A heurística considera somente material, não mobilidade ou posicionamento. A busca tem profundidade limitada e não garante vitória contra um adversário. A interface não salva partidas e não implementa jogo online; segue a variante didática, não as regras brasileiras oficiais completas. Os testes verificam cenários representativos, não todos os estados possíveis.

## 11. Referências

- IFS — Campus Itabaiana. *Projeto Inteligência Artificial*. Roteiro da disciplina, 2026.
- RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: Uma Abordagem Moderna*. 4. ed. Elsevier (referência indicada no roteiro).
- Documentação Python: https://docs.python.org/3/ (consulta recomendada).


### Materiais acadêmicos e videoaulas — Fase 03

- HARVARD. CS50 AI, [Search — notas](https://cs50.harvard.edu/ai/notes/0/) e [aula em vídeo](https://cs50.harvard.edu/ai/weeks/0/): estados, utilidade terminal, Minimax e profundidade limitada.
- UC BERKELEY. CS 188, [Minimax](https://inst.eecs.berkeley.edu/~cs188/textbook/games/minimax.html): fundamentação da recursão MAX/MIN e poda.
- TECH WITH TIM. [Python Checkers AI — parte 1](https://www.youtube.com/watch?v=RjdrFHEgV2o) e [parte 2](https://www.youtube.com/watch?v=mYbrH1Cl3nw): material complementar em inglês para entender busca aplicada a damas; o AIquerque possui regras e arquitetura próprias.
- Python, [dataclasses](https://docs.python.org/3/library/dataclasses.html) e [unittest](https://docs.python.org/3/library/unittest.html): representação de resultados e testes.

- UC BERKELEY. [CS 188 — Minimax e poda Alfa-Beta](https://inst.eecs.berkeley.edu/~cs188/textbook/games/minimax.html): limites alfa/beta e comparação em mesma profundidade.
- HARVARD. [CS50 AI — Search (vídeo e materiais)](https://cs50.harvard.edu/ai/weeks/0/): revisão de poda e avaliação para a apresentação.
- Python, [random](https://docs.python.org/3/library/random.html) e [time.perf_counter](https://docs.python.org/3/library/time.html#time.perf_counter): escolha aleatória e medições.

### Documentação complementar — Fase 04

- Python. [Tkinter](https://docs.python.org/pt-br/3/library/tkinter.html): widgets e ciclo de eventos.
- Python. [threading](https://docs.python.org/pt-br/3/library/threading.html) e [queue](https://docs.python.org/pt-br/3/library/queue.html): busca independente e comunicação com o thread da interface.
- HARVARD. [CS50 AI — Search](https://cs50.harvard.edu/ai/weeks/0/): revisão de Minimax e poda para a demonstração final.
