"""parse() reads sys.argv, DEBUG controls printing, and the package exports."""

import contextlib
import runpy
import io
import sys
import unittest
from unittest import mock

import arguments_parser
from arguments_parser import ArgumentsParser
from support import node


class ParseFromCommandLineTest(unittest.TestCase):
    def test_parse_reads_sys_argv_without_the_script_name(self):
        with mock.patch.object(sys, 'argv', ['app.py', 'serve', '--port', '80']):
            self.assertEqual(ArgumentsParser.parse().json(), node('serve', {'--port': '80'}))

    def test_parse_with_no_arguments_returns_none(self):
        with mock.patch.object(sys, 'argv', ['app.py']):
            self.assertIsNone(ArgumentsParser.parse())

    def test_parse_does_not_change_sys_argv(self):
        with mock.patch.object(sys, 'argv', ['app.py', 'serve']):
            ArgumentsParser.parse()
            self.assertEqual(sys.argv, ['app.py', 'serve'])


class DebugTest(unittest.TestCase):
    def setUp(self):
        self.original = ArgumentsParser.DEBUG

    def tearDown(self):
        ArgumentsParser.DEBUG = self.original

    def capture(self, *words):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            ArgumentsParser._parse(list(words))
        return output.getvalue()

    def test_debug_is_off_by_default(self):
        self.assertFalse(self.original)

    def test_no_output_when_debug_is_off(self):
        ArgumentsParser.DEBUG = False
        self.assertEqual(self.capture('serve', '--port', '80'), '')

    def test_output_when_debug_is_on(self):
        ArgumentsParser.DEBUG = True
        self.assertIn('key', self.capture('serve'))

    def test_debug_output_shows_each_word(self):
        ArgumentsParser.DEBUG = True
        text = self.capture('serve', '--port')
        self.assertIn('serve', text)
        self.assertIn('--port', text)

    def test_debug_method_prints_only_when_enabled(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            ArgumentsParser.DEBUG = False
            ArgumentsParser.debug('hidden')
            ArgumentsParser.DEBUG = True
            ArgumentsParser.debug('shown')
        self.assertEqual(output.getvalue(), 'shown\n')

    def test_debug_does_not_change_the_result(self):
        ArgumentsParser.DEBUG = True
        with contextlib.redirect_stdout(io.StringIO()):
            with_debug = ArgumentsParser._parse(['a', '--x=1', 'b']).json()
        ArgumentsParser.DEBUG = False
        self.assertEqual(with_debug, ArgumentsParser._parse(['a', '--x=1', 'b']).json())


class PackageTest(unittest.TestCase):
    def test_version_has_the_major_minor_patch_form(self):
        # Checks the format, not the value, so a release does not break the test.
        self.assertRegex(arguments_parser.__version__, r'^\d+\.\d+\.\d+$')

    def test_author(self):
        self.assertEqual(arguments_parser.__author__, 'Danny Vaca')

    def test_version_is_a_plain_string_literal(self):
        # pyproject.toml reads the version with setuptools' attr lookup, which reads the
        # source text. The value must stay a plain string literal for that to work.
        import ast
        import os
        path = os.path.join(os.path.dirname(arguments_parser.__file__), '__init__.py')
        with open(path) as source:
            tree = ast.parse(source.read())
        values = [node.value for node in tree.body
                  if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == '__version__' for t in node.targets)]
        self.assertEqual(len(values), 1)
        self.assertIsInstance(values[0], ast.Constant)
        self.assertIsInstance(values[0].value, str)

    def test_public_name_is_the_parser_class(self):
        self.assertEqual(arguments_parser.__all__, ['ArgumentsParser'])
        self.assertIs(arguments_parser.ArgumentsParser, ArgumentsParser)

    def test_module_entry_point_prints_the_parsed_result(self):
        # Running the package the way `python -m arguments_parser` does.
        output = io.StringIO()
        with mock.patch.object(sys, 'argv', ['arguments_parser', 'serve', '--port', '80']), \
                contextlib.redirect_stdout(output):
            runpy.run_module('arguments_parser.__main__', run_name='__main__')
        self.assertIn('"command": "serve"', output.getvalue())


if __name__ == '__main__':
    unittest.main()
