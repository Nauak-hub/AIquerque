"""Ponto de entrada do AIquerque: valida a estrutura inicial do projeto."""

# Importamos a versão do pacote para manter um único local de configuração.
from aiquerque import __version__


def main():
    """Exibe a identificação do projeto e confirma a execução do programa."""
    # Nesta fase, apenas verificamos se o Python consegue importar o pacote.
    # As regras do jogo e a IA serão implementadas nas próximas fases.
    print(f"AIquerque - v{__version__}")
    print("Ambiente configurado com sucesso!")


# Este bloco executa main() somente quando o arquivo é iniciado diretamente.
# Ao importar main.py em um teste, nenhuma mensagem será exibida por acidente.
if __name__ == "__main__":
    main()
