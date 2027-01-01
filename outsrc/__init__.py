from . import echo

from os import chdir; chdir(__file__.removesuffix("__init__.py")); del chdir
funcs = {"echo": echo.echo, }
funcs_audio = {"echo": echo.sndecho, }