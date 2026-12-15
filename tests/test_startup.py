"""Testes iniciais: verificam a configuração, não as regras do jogo."""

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
        self.assertEqual(__version__, "0.2.4")

    def test_main_output(self):
        """Verifica se main() exibe o nome, a versão e a confirmação."""
        # Captura as mensagens sem poluir a saída do executor de testes.
        output = StringIO()
        with redirect_stdout(output):
            main()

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
        )
        self.assertEqual(output.getvalue(), expected)


# Permite executar este arquivo diretamente, além da descoberta automática.
if __name__ == "__main__":
    unittest.main()
