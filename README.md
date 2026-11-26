# User lookup demo

A tiny Python and SQLite project for testing automated code review. It looks up a user by email using a parameterized query.

## Run tests

```bash
python -m unittest discover -s tests -v
```

The review exercise is to make a separate branch and replace the parameterized lookup in `app.py` with unsafe SQL string interpolation. Open a pull request for that branch and check whether the reviewer identifies the SQL injection risk. Keep the change limited to this disposable demo repository.
