"""Commands and subcommands: the words that are not flags."""

import unittest

from support import node, parse


class CommandTest(unittest.TestCase):
    def test_single_word_is_the_command(self):
        self.assertEqual(parse('serve'), node('serve'))

    def test_command_with_flags_after_it(self):
        self.assertEqual(parse('serve', '--port', '8080', '--verbose'), node('serve', {'--port': '8080', '--verbose': None}))

    def test_command_with_flags_before_it_returns_none(self):
        # The flag takes the command word as its value, so no command is left.
        self.assertIsNone(parse('--verbose', 'build'))

    def test_only_a_flag_returns_none(self):
        self.assertIsNone(parse('--help'))

    def test_only_flags_with_values_returns_none(self):
        self.assertIsNone(parse('--port', '8080'))

    def test_no_words_returns_none(self):
        self.assertIsNone(parse())

    def test_short_flag_is_read_as_a_word(self):
        self.assertEqual(parse('-n'), node('-n'))

    def test_short_flag_after_command_is_a_subcommand(self):
        self.assertEqual(parse('run', '-n'), node('run', subcommand=node('-n')))

    def test_command_with_equals_is_a_plain_word(self):
        self.assertEqual(parse('a=b'), node('a=b'))

    def test_command_with_spaces_is_one_word(self):
        self.assertEqual(parse('two words'), node('two words'))

    def test_empty_string_is_a_command(self):
        self.assertEqual(parse(''), node(''))

    def test_command_can_be_non_ascii(self):
        self.assertEqual(parse('compilar', '--modo=rápido'), node('compilar', {'--modo': 'rápido'}))


class SubcommandTest(unittest.TestCase):
    def test_two_words_make_a_subcommand(self):
        self.assertEqual(parse('remote', 'add'), node('remote', subcommand=node('add')))

    def test_subcommand_has_its_own_flags(self):
        self.assertEqual(
            parse('remote', 'add', '--name', 'origin'),
            node('remote', subcommand=node('add', {'--name': 'origin'})),
        )

    def test_flags_before_the_subcommand_belong_to_the_command(self):
        # Flags read before a plain word are the value of the flag, not the subcommand.
        self.assertEqual(parse('remote', '--verbose', 'add'), node('remote', {'--verbose': 'add'}))

    def test_flags_before_subcommand_with_equals_belong_to_the_command(self):
        self.assertEqual(
            parse('remote', '--name=origin', 'add', '--force'),
            node('remote', {'--name': 'origin'}, node('add', {'--force': None})),
        )

    def test_command_flag_then_subcommand_when_flag_has_no_value_word(self):
        self.assertEqual(
            parse('remote', '--verbose', '--name=x', 'add'),
            node('remote', {'--verbose': None, '--name': 'x'}, node('add')),
        )

    def test_three_words_make_a_chain(self):
        self.assertEqual(parse('a', 'b', 'c'), node('a', subcommand=node('b', subcommand=node('c'))))

    def test_four_words_make_a_longer_chain(self):
        self.assertEqual(
            parse('a', 'b', 'c', 'd'),
            node('a', subcommand=node('b', subcommand=node('c', subcommand=node('d')))),
        )

    def test_chain_keeps_flags_on_each_level(self):
        self.assertEqual(
            parse('a', '--x=1', 'b', '--y', '2', 'c', '--z'),
            node('a', {'--x': '1'}, node('b', {'--y': '2'}, node('c', {'--z': None}))),
        )

    def test_subcommand_flags_after_its_word(self):
        self.assertEqual(
            parse('git', 'commit', '--message', 'fix', '--amend'),
            node('git', subcommand=node('commit', {'--message': 'fix', '--amend': None})),
        )

    def test_subcommand_can_be_followed_by_only_a_flag(self):
        self.assertEqual(parse('git', 'status', '--short'), node('git', subcommand=node('status', {'--short': None})))

    def test_no_subcommand_means_none(self):
        self.assertIsNone(parse('git', '--short').get('subcommand'))


if __name__ == '__main__':
    unittest.main()
