from pacman.presentation.control import run
import sys
import os


def main() -> int:

    """Check the command line and start the game."""

    if len(sys.argv) > 2:
        print("Usage: python3 pac-man.py [config_file]")
        return 1

    config_path = "config.json"

    if len(sys.argv) == 2:
        config_path = os.path.abspath(sys.argv[1])

    if getattr(sys, "frozen", False):
        os.chdir(os.path.dirname(sys.executable))

    is_json = config_path.endswith(".json")
    file_exists = os.path.exists(config_path)

    if is_json and file_exists:
        print("Config loaded: ", config_path)
        run(config_path)
    else:
        print("File with .json don't exist, try again")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
