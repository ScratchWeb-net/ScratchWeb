from . import echo

funcs: dict[str, function] = {"echo": echo.echo}
funcs_audio: dict[str, function] = {"echo": echo.sndecho}