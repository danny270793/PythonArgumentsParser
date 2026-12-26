"""Flags: how --name, --name=value and flag values are read."""

import unittest

from support import node, parse


class FlagTest(unittest.TestCase):
    def test_flag_with_value_after_a_space(self):
        self.assertEqual(parse('serve', '--port', '8080'), node('serve', {'--port': '8080'}))

    def test_flag_with_value_written_with_equals(self):
        self.assertEqual(parse('build', '--output=dist'), node('build', {'--output': 'dist'}))

    def test_flag_without_value_at_the_end_is_none(self):
        self.assertEqual(parse('serve', '--verbose'), node('serve', {'--verbose': None}))

    def test_flag_without_value_before_another_flag_is_none(self):
        self.assertEqual(parse('serve', '--verbose', '--port', '1'), node('serve', {'--verbose': None, '--port': '1'}))

    def test_two_flags_without_values_are_both_none(self):
        self.assertEqual(parse('deploy', '--force', '--dry-run'), node('deploy', {'--force': None, '--dry-run': None}))

    def test_flag_followed_by_a_plain_word_takes_it_as_value(self):
        # 'extra' is not taken by --port, because the value is already set. It starts a subcommand.
        self.assertEqual(
            parse('serve', '--port', '8080', 'extra'),
            node('serve', {'--port': '8080'}, node('extra')),
        )

    def test_several_flags_keep_their_order(self):
        result = parse('run', '--b=1', '--a=2', '--c')
        self.assertEqual(list(result['flags']), ['--b', '--a', '--c'])

    def test_repeated_flag_keeps_the_last_value(self):
        self.assertEqual(parse('run', '--env=dev', '--env=prod'), node('run', {'--env': 'prod'}))

    def test_repeated_flag_without_value_then_with_value(self):
        self.assertEqual(parse('run', '--env', '--env=prod'), node('run', {'--env': 'prod'}))

    def test_flag_value_can_contain_spaces(self):
        self.assertEqual(parse('say', '--text', 'hello world'), node('say', {'--text': 'hello world'}))

    def test_flag_value_can_contain_equals_signs(self):
        self.assertEqual(parse('run', '--query=a=b'), node('run', {'--query': 'a=b'}))

    def test_flag_value_can_contain_many_equals_signs(self):
        self.assertEqual(parse('run', '--query=a=b=c=d'), node('run', {'--query': 'a=b=c=d'}))

    def test_flag_value_after_equals_can_be_empty(self):
        self.assertEqual(parse('run', '--name='), node('run', {'--name': ''}))

    def test_equals_value_with_equals_after_a_flag_without_value(self):
        self.assertEqual(parse('run', '--force', '--query=a=b=c'), node('run', {'--force': None, '--query': 'a=b=c'}))

    def test_space_value_can_look_like_a_flag_value(self):
        # A plain word after a flag is always taken as its value, even when it looks like a command.
        self.assertEqual(parse('run', '--mode', 'build'), node('run', {'--mode': 'build'}))

    def test_value_can_be_non_ascii(self):
        self.assertEqual(parse('greet', '--name=José'), node('greet', {'--name': 'José'}))

    def test_value_can_be_a_number_string(self):
        self.assertEqual(parse('run', '--retries', '0'), node('run', {'--retries': '0'}))

    def test_flag_name_is_case_sensitive(self):
        self.assertEqual(parse('run', '--Port=1', '--port=2'), node('run', {'--Port': '1', '--port': '2'}))

    def test_flag_named_with_dashes_inside(self):
        self.assertEqual(parse('run', '--dry-run', '--max-size=10'), node('run', {'--dry-run': None, '--max-size': '10'}))

    def test_bare_double_dash_is_a_flag_named_double_dash(self):
        self.assertEqual(parse('run', '--'), node('run', {'--': None}))

    def test_double_dash_equals_value_is_a_flag_named_double_dash(self):
        self.assertEqual(parse('run', '--=x'), node('run', {'--': 'x'}))

    def test_flag_with_double_equals_keeps_the_second_equals_as_value(self):
        self.assertEqual(parse('run', '--a=='), node('run', {'--a': '='}))

    def test_triple_dash_is_a_flag_too(self):
        self.assertEqual(parse('run', '---x=1'), node('run', {'---x': '1'}))


if __name__ == '__main__':
    unittest.main()
