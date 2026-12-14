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
        self.assertEqual(__version__, "0.2.2")

    def test_main_output(self):
        """Verifica se main() exibe o nome, a versão e a confirmação."""
        # Captura as mensagens sem poluir a saída do executor de testes.
        output = StringIO()
        with redirect_stdout(output):
            main()

        # Compara o conteúdo completo com as duas linhas esperadas.
        expected = f"AIquerque - v{__version__}\nAmbiente configurado com sucesso!\n"
        self.assertEqual(output.getvalue(), expected)


# Permite executar este arquivo diretamente, além da descoberta automática.
if __name__ == "__main__":
    unittest.main()
