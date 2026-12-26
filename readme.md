# Arguments Parser

A small library that turns command line arguments into a command, its flags and its subcommands. It has no dependencies and needs Python 3.8 or later.

## Install

```sh
pip install arguments-parser
```

## Usage

Create `app.py`:

```python
from arguments_parser import ArgumentsParser

arguments = ArgumentsParser.parse()  # reads sys.argv

if arguments is None:
    print('Usage: app.py <command> [flags]')
elif arguments.command == 'serve':
    port = arguments.flags.get('--port', '8000')
    verbose = '--verbose' in arguments.flags
    print(f'Serving on port {port}, verbose={verbose}')
else:
    print(f'Unknown command: {arguments.command}')
```

```sh
$ python app.py serve --port 8080 --verbose
Serving on port 8080, verbose=True
```

Flag names keep their `--` prefix. A flag without a value is stored as `None`, so check whether the key exists to know if it was passed.

## What you get back

`parse()` returns an object with `command`, `flags` and `subcommand`. Printing it shows them as JSON.

A flag can take its value after a space or after `=`:

```sh
$ python app.py build --output=dist
```

```json
{
    "command": "build",
    "flags": {
        "--output": "dist"
    },
    "subcommand": null
}
```

## Subcommands

Every extra word that is not a flag value becomes a subcommand, with its own flags:

```sh
$ python app.py remote add --name origin
```

```python
arguments.command                    # 'remote'
arguments.subcommand.command         # 'add'
arguments.subcommand.flags['--name'] # 'origin'
```

## Good to know

- A word right after a flag is read as that flag's value. In `remote --verbose add`, `add` is the value of `--verbose`, not a subcommand. Put flags that take no value at the end.
- `parse()` returns `None` when there is no command, for example with no arguments or with only `--help`.
- Only long flags (`--name`) are recognised. `-n` is read as a word.
- A value written with `=` stops at the next `=`: `--query=a=b` gives `a`.

## Debugging

Set `ArgumentsParser.DEBUG = True` before calling `parse()` to print each step.

## License

MIT. See [license.md](license.md).
