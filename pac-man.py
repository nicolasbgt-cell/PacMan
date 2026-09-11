import sys
import os


def main() -> int:

    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py <config_file>")
        return 1

    file = sys.argv[1].endswith(".json")
    file_is_here = os.path.exists(sys.argv[1])

    if file and file_is_here:
        print("Config loaded:", sys.argv[1])
    else:
        print("File with .json don't exist, try again")
        return 1


if __name__ == "__main__":
    sys.exit(main())
