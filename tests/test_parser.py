import os
import tempfile
import unittest

from parser.parser import Parser


class TestParser(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".vm",
            encoding="utf-8",
            delete=False
        )

        self.temp.write("""
            // Comentário
            push constant 10
            push local 0
            add
            pop argument 2 // Comentário final
            sub
            not
        """)

        self.temp.close()
        self.parser = Parser(self.temp.name)

    def tearDown(self):
        os.remove(self.temp.name)

    def test_has_more_commands(self):
        self.assertTrue(self.parser.hasMoreCommands())

    def test_push_command(self):
        self.parser.advance()

        self.assertEqual(self.parser.commandType(), "C_PUSH")
        self.assertEqual(self.parser.arg1(), "constant")
        self.assertEqual(self.parser.arg2(), 10)

    def test_arithmetic_command(self):
        self.parser.advance()
        self.parser.advance()
        self.parser.advance()

        self.assertEqual(self.parser.commandType(), "C_ARITHMETIC")
        self.assertEqual(self.parser.arg1(), "add")

    def test_pop_command(self):
        for _ in range(4):
            self.parser.advance()

        self.assertEqual(self.parser.commandType(), "C_POP")
        self.assertEqual(self.parser.arg1(), "argument")
        self.assertEqual(self.parser.arg2(), 2)

    def test_comments_are_ignored(self):
        self.assertEqual(len(self.parser.commands), 6)

    def test_arg2_on_arithmetic_raises_error(self):
        self.parser.advance()
        self.parser.advance()
        self.parser.advance()

        with self.assertRaises(ValueError):
            self.parser.arg2()

    def test_part2_commands(self):
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".vm",
            encoding="utf-8",
            delete=False
        ) as temp:
            temp.write("""
                label LOOP
                goto LOOP
                if-goto END
                function Main.main 2
                call Foo.bar 1
                return
            """)
            filename = temp.name

        try:
            parser = Parser(filename)

            expected = [
                ("C_LABEL", "LOOP", None),
                ("C_GOTO", "LOOP", None),
                ("C_IF", "END", None),
                ("C_FUNCTION", "Main.main", 2),
                ("C_CALL", "Foo.bar", 1),
                ("C_RETURN", None, None)
            ]

            for command_type, arg1, arg2 in expected:
                parser.advance()

                self.assertEqual(parser.commandType(), command_type)

                if arg1 is not None:
                    self.assertEqual(parser.arg1(), arg1)

                if arg2 is not None:
                    self.assertEqual(parser.arg2(), arg2)

        finally:
            os.remove(filename)


if __name__ == "__main__":
    unittest.main()
