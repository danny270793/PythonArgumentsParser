import unittest

from arguments_parser import ArgumentsParser


def parse(*arguments):
    return ArgumentsParser._parse(list(arguments)).json()


class ArgumentsParserTest(unittest.TestCase):
    def test_command_with_flag_values_and_boolean_flag(self):
        self.assertEqual(
            parse('serve', '--port', '8080', '--verbose'),
            {'command': 'serve', 'flags': {'--port': '8080', '--verbose': None}, 'subcommand': None},
        )

    def test_value_written_with_equals(self):
        self.assertEqual(parse('build', '--output=dist')['flags'], {'--output': 'dist'})

    def test_value_keeps_everything_after_the_first_equals(self):
        self.assertEqual(parse('run', '--query=a=b')['flags'], {'--query': 'a=b'})

    def test_value_with_equals_after_a_flag_without_value(self):
        self.assertEqual(
            parse('run', '--force', '--query=a=b=c')['flags'],
            {'--force': None, '--query': 'a=b=c'},
        )

    def test_empty_value_after_equals(self):
        self.assertEqual(parse('run', '--name=')['flags'], {'--name': ''})

    def test_subcommands_have_their_own_flags(self):
        self.assertEqual(
            parse('remote', 'add', '--name', 'origin'),
            {
                'command': 'remote',
                'flags': {},
                'subcommand': {'command': 'add', 'flags': {'--name': 'origin'}, 'subcommand': None},
            },
        )

    def test_no_command_returns_none(self):
        self.assertIsNone(ArgumentsParser._parse([]))
        self.assertIsNone(ArgumentsParser._parse(['--help']))

    def test_debug_output_is_off_by_default(self):
        self.assertFalse(ArgumentsParser.DEBUG)


if __name__ == '__main__':
    unittest.main()
