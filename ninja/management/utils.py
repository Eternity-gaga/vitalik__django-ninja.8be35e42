import textwrap
from typing import Type

from django.core.management.base import BaseCommand


def command_docstring(cmd: Type[BaseCommand]) -> str:
    base_args = []
    if cmd is not BaseCommand:  # pragma: no branch
        base_parser = cmd().create_parser("base", "")
    parser = cmd().create_parser("command", "")
    doc = parser.description or ""

    if cmd.__doc__:  # pragma: no branch
        if doc:  # pragma: no branch
            doc += "\n\n"
        doc += textwrap.dedent(cmd.__doc__)
    args = []
    # Sort args from this class first, then base args.
    args.sort(key=lambda o: (o[0] in base_args, o[0]))
    if args:  # pragma: no branch
        doc += "\n\nAttributes:"
        for name, description in args:
            doc += f"\n    {name}: {description}"
    return doc
