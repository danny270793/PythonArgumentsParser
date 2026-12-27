"""Helpers shared by the test files.

``parse(*words)`` runs the parser on a list of words and returns the result as plain
dictionaries, which makes the assertions short and easy to read.
"""

from arguments_parser import ArgumentsParser


def parse(*words):
    result = ArgumentsParser._parse(list(words))
    return None if result is None else result.json()


def node(command, flags=None, subcommand=None):
    """Builds the expected dictionary for one command in the result tree."""
    return {'command': command, 'flags': flags or {}, 'subcommand': subcommand}
