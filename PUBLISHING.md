# Publishing omie-data to PyPI

Follow these steps to publish the package so anyone can install it with `pip install omie-market-data`.

## 1. Create PyPI accounts

- **PyPI (production):** https://pypi.org/account/register/
- **TestPyPI (for testing):** https://test.pypi.org/account/register/

Keep your username and password safe; you’ll use them with twine.

## 2. Install build tools

```bash
pip install --upgrade build twine
```

## 3. Update package metadata (one-time)

Edit `setup.py` and set:

- `author` – your name or organization
- `author_email` – your email
- `url` – your repo URL (e.g. `https://github.com/yourusername/omie-data`)

Optionally add in `setup()`:

- `keywords=["omie", "electricity", "market", "spain", "iberian"]`
- `project_urls={"Source": "https://github.com/yourusername/omie-data"}`

## 4. Bump version (for each release)

- In `setup.py`: set `version="0.1.0"` (or next version, e.g. `"0.1.1"`).
- In `omie_data/__init__.py`: set `__version__ = "0.1.0"` to match.

Use [semantic versioning](https://semver.org/): 0.1.x for small fixes/features, 0.2.0 for breaking changes.

## 5. Build the package

From the project root (where `setup.py` is):

```bash
# Clean previous builds (optional)
# Remove or leave: build/, dist/, *.egg-info/

# Build source distribution and wheel
python -m build
```

This creates `dist/` with:

- `omie_data-0.1.0.tar.gz` (source)
- `omie_data-0.1.0-py3-none-any.whl` (wheel)

## 6. Upload to TestPyPI (recommended first)

```bash
python -m twine upload --repository testpypi dist/*
```

When prompted, use your **TestPyPI** username and password.

Test install:

```bash
pip install --index-url https://test.pypi.org/simple/ omie-data
```

Run your tests and notebook; if everything works, proceed to real PyPI.

## 7. Upload to PyPI (production)

```bash
python -m twine upload dist/*
```

Use your **PyPI** username and password.

After a short delay, the package will be available:

```bash
pip install omie-market-data
```

## 8. Create and use an API token (recommended)

PyPI recommends API tokens instead of your account password.

### On PyPI (pypi.org)

1. Log in at **https://pypi.org**.
2. Click your **username** (top right) → **Account settings**.
3. Scroll to **API tokens** → **Add API token**.
4. **Token name:** e.g. `omie-data-upload`.
5. **Scope:** choose **Entire account** (or **Project: omie-market-data** if the project already exists).
6. Click **Create token**.
7. **Copy the token immediately** — PyPI shows it only once (starts with `pypi-`).

### When twine asks for credentials

- **Username:** `__token__` (literally type those two underscores + the word token).
- **Password:** paste your API token (the long string starting with `pypi-`).

Example:
```
Username: __token__
Password: pypi-AgEIcHlwaS5vcmcW...
```

### TestPyPI (for test uploads)

1. Go to **https://test.pypi.org** → log in.
2. **Account settings** → **API tokens** → **Add API token**.
3. Create the token and use the same way: username `__token__`, password = token value.
4. When uploading to TestPyPI, use your **TestPyPI** token (not the main PyPI one).

For TestPyPI: create a token at https://test.pypi.org/manage/account/ under API tokens.

## 9. Checklist before each release

- [ ] Version bumped in `setup.py` and `omie_data/__init__.py`
- [ ] `README.md` and docs are up to date
- [ ] Tests / notebook run successfully
- [ ] `python -m build` runs without errors
- [ ] Test install from TestPyPI works
- [ ] Then upload to PyPI with `twine upload dist/*`

## 10. After publishing

- Add the PyPI badge to your README:  
  `[![PyPI version](https://badge.fury.io/py/omie-market-data.svg)](https://badge.fury.io/py/omie-market-data)`
- Tag the release in Git:  
  `git tag v0.1.0 && git push origin v0.1.0`
- Create a GitHub release pointing to that tag and paste the changelog.

Once this is done, anyone can use:

```bash
pip install omie-market-data
```

and in Python:

```python
from omie_data import get_omie_data, get_omie_url
```
