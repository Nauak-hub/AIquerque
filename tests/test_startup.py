"""Testes iniciais: verificam a versão e a saída da demonstração."""

# unittest executa os testes; StringIO e redirect_stdout capturam a saída.
import unittest
from io import StringIO
from contextlib import redirect_stdout

from aiquerque import __version__
from main import main


class TestStartup(unittest.TestCase):
    """Valida o ponto de entrada e a identificação da versão atual."""

    def test_version(self):
        """Confirma que a versão desta etapa está definida no pacote."""
        self.assertEqual(__version__, "0.2.10")

    def test_main_output(self):
        """Verifica a saída completa, incluindo captura, promoção, turnos e resultados."""
        # Captura as mensagens sem poluir a saída do executor de testes.
        output = StringIO()
        with redirect_stdout(output):
            # --demo preserva a demonstração não interativa das etapas anteriores.
            main(["--demo"])

        # Compara o conteúdo completo com a identificação e o tabuleiro esperados.
        expected = (
            f"AIquerque - v{__version__}\n"
            "Ambiente configurado com sucesso!\n"
            "  0 1 2 3 4 5 6 7\n"
            "0 . p . p . p . p\n"
            "1 p . p . p . p .\n"
            "2 . p . p . p . p\n"
            "3 . . . . . . . .\n"
            "4 . . . . . . . .\n"
            "5 b . b . b . b .\n"
            "6 . b . b . b . b\n"
            "7 b . b . b . b .\n"
            "Legenda: b/p = branca/preta; B/P = damas; . = vazia\n"
            "Brancas: 12 | Pretas: 12\n"
            "Movimentos comuns das brancas: 7\n"
            "Movimento: (5, 0) -> (4, 1)\n"
            "  0 1 2 3 4 5 6 7\n"
            "0 . p . p . p . p\n"
            "1 p . p . p . p .\n"
            "2 . p . p . p . p\n"
            "3 . . . . . . . .\n"
            "4 . b . . . . . .\n"
            "5 . . b . b . b .\n"
            "6 . b . b . b . b\n"
            "7 b . b . b . b .\n"
            "\nCenario de captura:\n"
            "  0 1 2 3 4 5 6 7\n"
            "0 . . . . . . . .\n"
            "1 . . . . . . . .\n"
            "2 . . . p . . . .\n"
            "3 . . . . . . . .\n"
            "4 . p . . . . . .\n"
            "5 b . . . . . . .\n"
            "6 . . . . . . . .\n"
            "7 . . . . . . . .\n"
            "Jogadas legais das brancas: 1\n"
            "Caminho: ((5, 0), (3, 2), (1, 4))\n"
            "Capturas: ((4, 1), (2, 3))\n"
            "Tabuleiro apos a captura:\n"
            "  0 1 2 3 4 5 6 7\n"
            "0 . . . . . . . .\n"
            "1 . . . . b . . .\n"
            "2 . . . . . . . .\n"
            "3 . . . . . . . .\n"
            "4 . . . . . . . .\n"
            "5 . . . . . . . .\n"
            "6 . . . . . . . .\n"
            "7 . . . . . . . .\n"
            "Brancas: 1 | Pretas: 0\n"
            "\nCenario de promocao:\n"
            "  0 1 2 3 4 5 6 7\n"
            "0 . . . B . . . .\n"
            "1 . . . . . . . .\n"
            "2 . . . . . . . .\n"
            "3 . . . . . . . .\n"
            "4 . . . . . . . .\n"
            "5 . . . . . . . .\n"
            "6 . . . . . . . .\n"
            "7 . . . . . . . .\n"
            "Promovida: True\n"
            "Dama apos recuar:\n"
            "  0 1 2 3 4 5 6 7\n"
            "0 . . . . . . . .\n"
            "1 . . B . . . . .\n"
            "2 . . . . . . . .\n"
            "3 . . . . . . . .\n"
            "4 . . . . . . . .\n"
            "5 . . . . . . . .\n"
            "6 . . . . . . . .\n"
            "7 . . . . . . . .\n"
            "\nCenario de turnos:\n"
            "Jogador da vez: white\n"
            "Jogador da vez: black\n"
            "Jogador da vez: white\n"
            "Turnos completos: 2\n"
            "\nCenario de resultado:\n"
            "Resultado inicial: None\n"
            "Vencedor: white\n"
            "Resultado por repeticao: draw\n"
            "Turnos sem captura ou promocao: 8\n"
        )
        self.assertEqual(output.getvalue(), expected)


# Permite executar este arquivo diretamente, além da descoberta automática.
if __name__ == "__main__":
    unittest.main()
