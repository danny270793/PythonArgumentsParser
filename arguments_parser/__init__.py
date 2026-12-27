"""Command line argument parser.

Import the public class from the package:

    from arguments_parser import ArgumentsParser

The implementation is in ``arguments_parser/parser.py``. Only the names listed in
``__all__`` are meant for users of the library.
"""

__version__ = "0.0.1"  # x-release-please-version
__author__ = 'Danny Vaca'

from arguments_parser.parser import ArgumentsParser

__all__ = ['ArgumentsParser']
