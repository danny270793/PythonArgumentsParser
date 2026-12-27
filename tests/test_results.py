"""The result object: its attributes, json() and str()."""

import json
import unittest

from arguments_parser import ArgumentsParser
from support import node, parse


class ResultTest(unittest.TestCase):
    def test_attributes_of_a_result(self):
        result = ArgumentsParser._parse(['serve', '--port', '8080'])
        self.assertEqual(result.command, 'serve')
        self.assertEqual(result.flags, {'--port': '8080'})
        self.assertIsNone(result.subcommand)

    def test_subcommand_is_an_arguments_parser_object(self):
        result = ArgumentsParser._parse(['remote', 'add'])
        self.assertIsInstance(result.subcommand, ArgumentsParser)
        self.assertEqual(result.subcommand.command, 'add')

    def test_json_of_a_command_without_subcommand_has_null(self):
        self.assertEqual(ArgumentsParser('x', {}, None).json(), {'command': 'x', 'flags': {}, 'subcommand': None})

    def test_json_nests_subcommands(self):
        inner = ArgumentsParser('b', {'--f': None}, None)
        outer = ArgumentsParser('a', {}, inner)
        self.assertEqual(outer.json(), node('a', subcommand=node('b', {'--f': None})))

    def test_str_is_indented_json_of_json(self):
        result = ArgumentsParser('serve', {'--port': '1'}, None)
        self.assertEqual(str(result), json.dumps(result.json(), indent=4))

    def test_str_can_be_read_back_as_json(self):
        result = ArgumentsParser('serve', {'--verbose': None}, None)
        self.assertEqual(json.loads(str(result)), result.json())

    def test_str_is_valid_json_for_a_nested_result(self):
        result = ArgumentsParser._parse(['a', '--x=1', 'b', 'c'])
        self.assertEqual(json.loads(str(result)), result.json())

    def test_json_returns_a_new_dictionary_each_time(self):
        result = ArgumentsParser('x', {}, None)
        result.json()['command'] = 'changed'
        self.assertEqual(result.command, 'x')

    def test_flags_dictionary_is_shared_with_the_result(self):
        flags = {'--a': '1'}
        self.assertIs(ArgumentsParser('x', flags, None).flags, flags)

    def test_none_is_returned_for_no_command_not_an_empty_result(self):
        self.assertIsNone(ArgumentsParser._parse([]))

    def test_parse_matches_parse_of_the_same_words(self):
        words = ['deploy', '--env=prod', 'app', '--force']
        self.assertEqual(ArgumentsParser._parse(words).json(), parse(*words))


if __name__ == '__main__':
    unittest.main()
