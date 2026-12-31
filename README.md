# Enterprise Policy Lifecycle Management System

Track corporate policy versions and review cycles.

## Getting started

Requires Python 3.11 or newer. The application uses the standard library and SQLite.

```sh
python app.py --seed
```

Open `http://127.0.0.1:8000`. The `--seed` flag adds an illustrative example to an empty workspace. Omit it to start without sample data.

## Workflow

1. Create a policy record with its version and owner.
2. Move the lifecycle stage through draft, review, approved or retired.
3. Set the next review date and update the record when the version changes.

Records can be edited, archived and restored. Use the JSON export to retain active records. To choose a database location or port, run `python app.py --database workspace.sqlite3 --port 8001`.

## Project structure

`app.py` contains the local web interface, record storage and calculations. `project_config.py` defines the workspace fields and metric. `test_app.py` exercises the main workflow. The local database is created on first run.

## Tests

```sh
python -m unittest -v
```

## Scope and assumptions

This is a single-user local prototype. Example values and scoring scales are illustrative. Currency amounts must use a consistent currency. Users supply the applicable obligations and review judgments. Enterprise deployment, multi-user collaboration and regulatory certification are outside the current implementation.
