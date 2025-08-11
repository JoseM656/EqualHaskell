# cli/parser.py
import sys

def parse_arguments():
    """
    Parse CLI arguments for EqualHaskell.
    Supports:
      -r file1=file2
      -r file1 = file2
    """
    args = sys.argv[1:]

    if "-h" in args or "--help" in args:
        print_usage()
        sys.exit(0)

    # Encontrar índice de -r o --routes
    if "-r" in args:
        idx = args.index("-r")
    elif "--routes" in args:
        idx = args.index("--routes")
    else:
        print("[ERROR] Missing -r option.")
        print_usage()
        sys.exit(2)

    # Tomar solo lo que sigue a -r
    route_args = []
    for arg in args[idx+1:]:
        if arg.startswith("-") and arg not in ("=",):  # por si después hay más flags
            break
        route_args.append(arg)

    if not route_args:
        print("[ERROR] Missing file paths after -r.")
        print_usage()
        sys.exit(2)

    # Unir y dividir por "="
    joined = " ".join(route_args)
    parts = [p.strip() for p in joined.split("=")]
    if len(parts) != 2:
        print("[ERROR] Invalid format. Use: -r <file1> = <file2>")
        sys.exit(2)

    file1_path, file2_path = parts

    if not file1_path or not file2_path:
        print("[ERROR] Missing file paths.")
        sys.exit(2)

    return file1_path, file2_path


def print_usage():
    print(
        "Usage:\n"
        "  equalhaskell -r <file1_path> = <file2_path>\n"
        "Examples:\n"
        "  equalhaskell -r ./a.txt=./b.txt\n"
        "  equalhaskell -r ./a.txt = ./b.txt\n"
    )
