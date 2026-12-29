from requests import get

def echo(arg: str, cmd: str):
    return "Argument: {}\nCommand: {}".format(arg, cmd)

def sndecho(arg: str, cmd: str):
    return get(f"https://synthesis-service.scratch.mit.edu/synth?locale=en-US&gender=female&text=Argument:%20{arg},%20Command:%20{cmd}").content