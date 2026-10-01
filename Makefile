install:
		pip install -r requirements.txt

run:
		python3 pac-man.py config.json

debug:
		python3 -m pdb pac-man.py config.json

clean:
		find . -type d -name "__pycache__" -exec rm -rf {} +
		find . -type d -name ".mypy_cache" -exec rm -rf {} +
		find . -type d -name ".pytest_cache" -exec rm -rf {} +
		rm -rf build dist

package: clean
		python3 -m pip install pyinstaller
		python3 -m PyInstaller --noconfirm --name pacman \
			--add-data "assets:assets" pac-man.py
		cp config.json dist/pacman/config.json
		cp PACKAGE_README.txt dist/pacman/README.txt
		cd dist && zip -qr ../pacman-linux.zip pacman

lint:
		flake8 .
		mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs