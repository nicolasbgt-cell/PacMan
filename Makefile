venv:
		python3 -m venv pac_venv

install: venv
		pac_venv/bin/pip install -r requirements.txt

run: install
		pac_venv/bin/python3 pac-man.py config.json

debug: install
		pac_venv/bin/python3 -m pdb pac-man.py config.json

clean:
		find . -type d -name "__pycache__" -exec rm -rf {} +
		find . -type d -name ".mypy_cache" -exec rm -rf {} +
		find . -type d -name ".pytest_cache" -exec rm -rf {} +
		rm -rf pac_venv

lint: install
		flake8 .
		mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: install
		flake8 .
		mypy . --strict