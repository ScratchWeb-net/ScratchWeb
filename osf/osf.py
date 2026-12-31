from requests import get
import argparse
from json import loads
from os import chdir; chdir(__file__.removesuffix("osf.py")); del chdir
from pickle import dump, load

repos = open("repos.txt", "rt").readlines()

def install_get(url):
    print(f"Installing from {url}...")

    metadata = loads(get(url).text)
    print("\x1b[H\x1b[2J\x1b[3J", end="") # clear terminal
    print(f"Function name: {metadata["name"]}")
    print(f"Function description: {metadata["desc"]}")
    print(f"View full description at: {metadata["longdesc"]}")
    print(f"View source code at: {metadata["code"]}")
    print(f"URI schemes used by function:")
    for i, j in metadata["uris"].items():
        if j[1] is not None and j[0] is None:
            t = "Audio function"
        elif j[0] is not None and j[1] is None:
            t = "Text function"
        else:
            t = "Audio/text function"
        print(f"\t`{i}:` - {t}")
    confirmation = input("\nDo you want to install this function (y/n)?")
    confirmation = confirmation.lower() == "y"
    if confirmation:
        name = metadata["code"].split("/")[-1]
        print(f"Downloading {name}...")

        data = get(metadata["code"]).text
        with open("../outsrc/" + name, "xt") as file:
            file.write(data)

        print("Downloaded.")
        print("Installing...")
        exit()
    else:
        print("Function rejected, finding other versions...")

def install_find(args):
    funcname = args.funcname
    for i in repos:
        print(f"Locating {funcname} in repository {i}...")
        conts = get(i).text
        funcs = conts.splitlines()[2:]
        funcs = dict(map(lambda x:x.split("/"), funcs))
        if funcname in funcs:
            print(f"Found {funcname} in this repository")
            install_get(conts.splitlines()[0] + funcs[funcname])
    print(f"ERROR! Could not find {funcname} in any repositories.")

subcommands = {"install": install_find}

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(help="subcommands")

    install = sub.add_parser("install", help="install a function")
    install.add_argument("funcname", help="name of function to install")
    install.set_defaults(sc="install")

    uninstall = sub.add_parser("uninstall", help="uninstall a function")
    uninstall.add_argument("funcname", help="name of function to uninstall")
    uninstall.set_defaults(sc="uninstall")

    list = sub.add_parser("list", help="list installed functions")
    list.set_defaults(sc="list")

    search = sub.add_parser("search", help="search functions in repositories")
    search.add_argument("term", help="search term")
    search.set_defaults(sc="search")

    repoadd = sub.add_parser("repoadd", help="add a repository")
    repoadd.add_argument("repourl", help="repo's funcs.txt URL")
    repoadd.set_defaults(sc="repoadd")

    repodelete = sub.add_parser("repodelete", help="delete a repository")
    repodelete.add_argument("repourl", help="repo's funcs.txt URL")
    repodelete.set_defaults(sc="repodelete")

    repolist = sub.add_parser("repolist", help="list added repositories")
    repolist.set_defaults(sc="repolist")

    args = parser.parse_args()
    subcommands[args.sc](args)

if __name__ == "__main__":
    main()