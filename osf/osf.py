import requests
import argparse

repos = open("repos.txt", "rt").readlines()

def install_find(args):
    funcname = args.FuncName
    for i in repos:
        print(f"Locating {funcname} in repository {i}...")
        conts = requests.get(i).text
        funcs = conts.splitlines()[2:]
        funcs = list(map(lambda x:x.split("/")[0], funcs))
        if funcname in funcs:
            print(f"Found {funcname} in this repository")
            #install_get(conts, funcname)
            return
    print(f"ERROR! Could not find {funcname} in any repositories.")

subcommands = {"install": install_find}

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(help="subcommands")

    install = sub.add_parser("install", help="install a function")
    install.add_argument("FuncName", help="name of function to install")
    install.set_defaults(sc="install")

    uninstall = sub.add_parser("uninstall", help="uninstall a function")
    uninstall.add_argument("FuncName", help="name of function to uninstall")
    uninstall.set_defaults(sc="uninstall")

    list = sub.add_parser("list", help="list installed functions")
    list.set_defaults(sc="list")

    search = sub.add_parser("search", help="search functions in repositories")
    search.add_argument("Term", help="search term")
    search.set_defaults(sc="search")

    repoadd = sub.add_parser("repoadd", help="add a repository")
    repoadd.add_argument("RepoURL", help="repo's func.txt URL")
    repoadd.set_defaults(sc="repoadd")

    repodelete = sub.add_parser("repodelete", help="delete a repository")
    repodelete.add_argument("RepoURL", help="repo's func.txt URL")
    repodelete.set_defaults(sc="repodelete")

    repolist = sub.add_parser("repolist", help="list added repositories")
    repolist.set_defaults(sc="repolist")

    args = parser.parse_args()
    subcommands[args.sc](args)

if __name__ == "__main__":
    main()