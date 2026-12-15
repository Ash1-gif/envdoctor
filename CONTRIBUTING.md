# Contributing

Use a fresh Python 3.11+ virtual environment. Run `python -m pip install -e .`
and `python -m unittest discover -s tests -v`. Use synthetic values in reports.

Pick one small change per pull request. Include the command, expected exit code
and a regression test. Keep sample secrets out of stdout and stderr.

Starter tasks

- Add a test for quoted multiline values with a comment after the closing quote.
- Add a test for --env and --example using paths containing spaces.
- Add a Flask example with one valid and one invalid setup in its README.
