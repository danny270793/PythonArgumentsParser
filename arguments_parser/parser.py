"""The parser itself: turns a list of command line words into a tree of commands.

The public name is re-exported from ``arguments_parser/__init__.py``, so callers keep
writing ``from arguments_parser import ArgumentsParser``. The code lives in its own
module so that the package entry point and the public API stay small and easy to read.
"""

import json
import sys


class ArgumentsParser:
    """One parsed command: its name, its flags, and the command that follows it, if any.

    Parsing is a single pass over the words:

    * A word starting with ``--`` is a flag. ``--name=value`` stores the value directly.
      ``--name`` alone is stored as ``None`` and may take the next word as its value.
    * Any other word that is not the value of a flag starts a subcommand. The rest of the
      words are parsed again by a new call, so ``a b c`` becomes a chain of commands.
    """

    # When True, every step of the parse is printed. It is off by default because the
    # output is only useful while debugging the parser itself.
    DEBUG = False

    @staticmethod
    def debug(*a, **b):
        # Print only when debugging is on. Checking the flag here keeps every call site short.
        if ArgumentsParser.DEBUG:
            print(*a, **b)

    @staticmethod
    def parse():
        # sys.argv[0] is the script name, so it is skipped.
        return ArgumentsParser._parse(sys.argv[1:])

    @staticmethod
    def _parse(arguments):
        # The loop keeps two pieces of state:
        #   last_key - the flag waiting for its value, or None when no flag is waiting.
        #   command  - the command name found so far, or None before the first word.
        last_key = None
        command = None
        flags = {}
        for index, key in enumerate(arguments):
            ArgumentsParser.debug('key', key)
            if last_key == None:
                ArgumentsParser.debug('\t', 'last_key == None')
                if key.startswith('--'):
                    ArgumentsParser.debug('\t', f'{key}.startswith(\'--\')')
                    if '=' in key:
                        # The value is everything after the first '='. A second '=' is not
                        # a separator, so '--query=a=b' gives 'a=b'.
                        ArgumentsParser.debug('\t', f'\'=\' in {key}')
                        key_value = key.split('=', 1)
                        flags[key_value[0]] = key_value[1]
                    else:
                        # No value yet. The next word may be the value, so remember the flag.
                        ArgumentsParser.debug('\t', f'\'=\' not in {key}')
                        flags[key] = None
                        last_key = key
                else:
                    ArgumentsParser.debug('\t', f'not {key}.startswith(\'--\')')
                    if command != None:
                        # A second plain word means a subcommand starts here. Everything from
                        # this word onward is parsed as its own command.
                        subcommand = ArgumentsParser._parse(arguments[index:])
                        command = ArgumentsParser(command, flags, subcommand)
                        return command
                    command = key
            else:
                # The previous flag had no value yet, so this word is either its value
                # or another flag.
                if key.startswith('--'):
                    ArgumentsParser.debug('\t', f'{key}.startswith(\'--\')')
                    # The waiting flag gets no value, because this word is another flag.
                    flags[last_key] = None
                    if '=' in key:
                        ArgumentsParser.debug('\t', f'\'=\' in {key}')
                        key_value = key.split('=', 1)
                        flags[key_value[0]] = key_value[1]
                        last_key = None
                    else:
                        ArgumentsParser.debug('\t', f'\'=\' not in {key}')
                        flags[key] = None
                        last_key = key
                else:
                    # A plain word is the value of the waiting flag.
                    ArgumentsParser.debug('\t', f'not {key}.startswith(\'--\')')
                    flags[last_key] = key
                    last_key = None
            ArgumentsParser.debug('command', command, 'flags', flags)

        # Reaching the end with a command name means it has no subcommand.
        # Without a command name the result is None.
        if command != None:
            return ArgumentsParser(command, flags, None)

    def __init__(self, command, flags, subcommand):
        self.command = command
        self.flags = flags
        self.subcommand = subcommand

    def json(self):
        # A plain dictionary tree, so the result can be printed or serialised.
        return {'command': self.command, 'flags': self.flags, 'subcommand': None if self.subcommand is None else self.subcommand.json()}

    def __str__(self):
        return json.dumps(self.json(), indent=4)
