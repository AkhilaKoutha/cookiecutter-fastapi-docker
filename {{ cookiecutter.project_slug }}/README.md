# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements-dev.txt
pre-commit install
uvicorn {{ cookiecutter.package_name }}.main:app --reload