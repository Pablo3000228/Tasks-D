import unittest

from task_1 import caesar_cipher


class CaesarCipherTests(unittest.TestCase):
    def test_english_example(self):
        self.assertEqual(caesar_cipher("Hello, World!", 3), "Khoor, Zruog!")

    def test_russian_yo_and_wraparound(self):
        self.assertEqual(caesar_cipher("ЕеЁёЯя", 1), "ЁёЖжАа")

    def test_mixed_text_preserves_unhandled_characters(self):
        self.assertEqual(caesar_cipher("Zz Яя, café 42!", 1), "Aa Аа, dbgé 42!")

    def test_decrypt_reverses_large_and_negative_shifts(self):
        original = "Привет, World! Ёж 42"
        for step in (0, 100, -100):
            with self.subTest(step=step):
                encrypted = caesar_cipher(original, step)
                self.assertEqual(
                    caesar_cipher(encrypted, step, decrypt=True), original
                )

    def test_empty_text(self):
        self.assertEqual(caesar_cipher("", 3), "")


if __name__ == "__main__":
    unittest.main()
