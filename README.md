# Calculator

Simple command-line calculator that evaluates single binary expressions like `3 + 5`.

## Usage

- Run the calculator:

```bash
python3 calculator.py
```

- Enter expressions on one line separated by spaces, for example:

```
3 + 5
10 / 2
```

- Type `quit` to exit.

## Tests

Install the test dependency and run the test suite:

```bash
pip3 install -r requirements.txt
python3 -m pytest -v
```

## Continuous Integration

A GitHub Actions workflow is included at `.github/workflows/ci.yml` to run the test suite on push and pull requests.
