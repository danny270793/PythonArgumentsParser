"""Lets the package be run directly, for example ``python -m arguments_parser serve --port 80``.

It parses the arguments and prints the result as JSON, which makes it a quick way to see
how a command line is split.
"""

from arguments_parser import ArgumentsParser

if __name__ == '__main__':
    command = ArgumentsParser.parse()
    print('command')
    print(command)
