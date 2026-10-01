import sys
from pathlib import Path


def get_base_dir() -> Path:
    """Return the folder that contains the game resources."""
    bundle_dir = getattr(sys, "_MEIPASS", None)
    if bundle_dir is not None:
        return Path(bundle_dir)
    return Path(__file__).resolve().parent.parent


def asset_path(*parts: str) -> Path:
    """Build the path of a file located in the game folder."""
    return get_base_dir().joinpath(*parts)
