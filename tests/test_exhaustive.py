"""Tries every short combination of words from a small alphabet.

Hand-written cases cover the cases we thought of. These tests cover the ones we did not:
every sequence of up to three words from the alphabet below is parsed, and the result
must always satisfy the rules that the parser promises.
"""

import itertools
import json
import unittest

from arguments_parser import ArgumentsParser

# One word of each kind: a command, a flag, a flag with a value, a value, an empty word,
# a word with spaces, a short flag, and a word with several equals signs.
ALPHABET = ['serve', '--port', '--port=80', '80', '', 'two words', '-n', '--q=a=b']


def all_sequences(max_length):
    for length in range(max_length + 1):
        yield from itertools.product(ALPHABET, repeat=length)


def chain_length(result):
    count = 1
    while result.subcommand is not None:
        result = result.subcommand
        count += 1
    return count


def expected_commands(words):
    """An independent model of the rules, written from the spec and not from the code.

    Returns the plain words that start a command, in order. A plain word is taken as the
    value of the flag before it when that flag is still waiting for a value.
    """
    commands = []
    waiting_for_value = False
    for word in words:
        if word.startswith('--'):
            # A flag written as --name=value does not wait. A bare --name waits for a value.
            waiting_for_value = '=' not in word
        elif waiting_for_value:
            waiting_for_value = False
        else:
            commands.append(word)
    return commands


class ExhaustiveTest(unittest.TestCase):
    def test_parsing_never_raises_and_always_serialises(self):
        for words in all_sequences(3):
            with self.subTest(words=words):
                result = ArgumentsParser._parse(list(words))
                if result is not None:
                    self.assertEqual(json.loads(str(result)), result.json())

    def test_result_is_none_exactly_when_the_model_finds_no_command(self):
        for words in all_sequences(3):
            with self.subTest(words=words):
                result = ArgumentsParser._parse(list(words))
                self.assertEqual(result is None, not expected_commands(words))

    def test_command_chain_matches_the_model(self):
        for words in all_sequences(3):
            with self.subTest(words=words):
                commands = expected_commands(words)
                result = ArgumentsParser._parse(list(words))
                if not commands:
                    continue
                self.assertEqual(result.command, commands[0])
                self.assertEqual(chain_length(result), len(commands))
                node = result
                for expected in commands[1:]:
                    node = node.subcommand
                    self.assertEqual(node.command, expected)

    def test_every_flag_key_starts_with_double_dash(self):
        for words in all_sequences(3):
            with self.subTest(words=words):
                node = ArgumentsParser._parse(list(words))
                while node is not None:
                    for key in node.flags:
                        self.assertTrue(key.startswith('--'), key)
                    node = node.subcommand

    def test_flag_values_are_strings_or_none(self):
        for words in all_sequences(3):
            with self.subTest(words=words):
                node = ArgumentsParser._parse(list(words))
                while node is not None:
                    for value in node.flags.values():
                        self.assertTrue(value is None or isinstance(value, str), value)
                    node = node.subcommand


if __name__ == '__main__':
    unittest.main()
