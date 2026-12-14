"""Testes da representação de jogadas, independentes do tabuleiro."""

import unittest
from dataclasses import FrozenInstanceError

from aiquerque.move import Move


class TestMove(unittest.TestCase):
    """Verifica a estrutura, a validação e a imutabilidade de Move."""

    def test_normal_move(self):
        """Uma jogada comum armazena origem e destino, sem capturas."""
        move = Move(((5, 0), (4, 1)))
        self.assertEqual(move.path, ((5, 0), (4, 1)))
        self.assertEqual(move.captures, ())

    def test_single_capture(self):
        """Uma captura armazena o salto e a casa da peça adversária."""
        move = Move(((5, 0), (3, 2)), ((4, 1),))
        self.assertEqual(move.path, ((5, 0), (3, 2)))
        self.assertEqual(move.captures, ((4, 1),))

    def test_multiple_captures(self):
        """Dois saltos são armazenados como um único turno."""
        move = Move(((5, 0), (3, 2), (1, 4)), ((4, 1), (2, 3)))
        self.assertEqual(len(move.path), 3)
        self.assertEqual(move.captures, ((4, 1), (2, 3)))

    def test_short_path(self):
        """Sem origem e destino, a representação deve ser rejeitada."""
        for path in ((), ((5, 0),)):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    Move(path)

    def test_invalid_coordinate_format(self):
        """Rejeita casas sem exatamente duas coordenadas em uma tupla."""
        for square in ((1,), (1, 2, 3), [1, 2], '12'):
            with self.subTest(square=square):
                with self.assertRaises(ValueError):
                    Move(((5, 0), square))

    def test_invalid_coordinate_type(self):
        """Rejeita valores que não são inteiros, inclusive booleanos."""
        for coordinate in (True, 1.5, '1', None):
            with self.subTest(coordinate=coordinate):
                with self.assertRaises(ValueError):
                    Move(((5, 0), (coordinate, 1)))

    def test_coordinate_out_of_bounds(self):
        """As linhas e colunas devem estar entre 0 e 7."""
        for square in ((-1, 0), (8, 0), (0, -1), (0, 8)):
            with self.subTest(square=square):
                with self.assertRaises(ValueError):
                    Move(((5, 0), square))

    def test_invalid_capture_coordinate(self):
        """As casas capturadas também precisam estar dentro do tabuleiro."""
        with self.assertRaises(ValueError):
            Move(((5, 0), (3, 2)), ((8, 1),))

    def test_mutable_sequences_rejected(self):
        """Listas não são aceitas, pois poderiam alterar a jogada depois."""
        with self.assertRaises(ValueError):
            Move([(5, 0), (4, 1)])
        with self.assertRaises(ValueError):
            Move(((5, 0), (3, 2)), [(4, 1)])

    def test_multiple_steps_without_capture(self):
        """Uma jogada comum não pode representar vários deslocamentos."""
        with self.assertRaises(ValueError):
            Move(((5, 0), (4, 1), (3, 2)))

    def test_inconsistent_capture_count(self):
        """O número de capturas deve coincidir com o número de saltos."""
        with self.assertRaises(ValueError):
            Move(((5, 0), (3, 2), (1, 4)), ((4, 1),))
        with self.assertRaises(ValueError):
            Move(((5, 0), (3, 2)), ((4, 1), (2, 3)))

    def test_immutable_move(self):
        """Não é possível substituir o caminho ou as capturas de uma jogada."""
        move = Move(((5, 0), (4, 1)))
        with self.assertRaises(FrozenInstanceError):
            move.path = ((5, 0), (4, 3))
        with self.assertRaises(FrozenInstanceError):
            move.captures = ((4, 1),)

    def test_equality_by_value(self):
        """Jogadas de mesmo conteúdo são iguais, mesmo sendo objetos distintos."""
        first = Move(((5, 0), (4, 1)))
        second = Move(((5, 0), (4, 1)))
        different = Move(((5, 2), (4, 3)))
        self.assertEqual(first, second)
        self.assertNotEqual(first, different)


if __name__ == "__main__":
    unittest.main()
