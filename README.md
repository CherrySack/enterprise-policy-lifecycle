# Enterprise Policy Lifecycle Management System

Track corporate policy versions and review cycles.

![Workspace overview](screenshot.png)

## Features

- Dashboard with status distribution, review dates and record summaries
- Searchable record register with editing, archiving and restoration
- Business-specific fields and calculated assessments
- JSON export and validated import of workspace records
- Optional illustrative dataset and automated tests

## Quick start

Python 3.11 or newer is required. The app uses the standard library and SQLite.

```sh
python app.py --seed
```

Open `http://127.0.0.1:8000`. Omit `--seed` for an empty workspace. To choose a database and port, run `python app.py --database workspace.sqlite3 --port 8001`.

## Workflow

1. Create a policy record with its version and owner.
2. Move the lifecycle stage through draft, review, approved or retired.
3. Set the next review date and update the record when the version changes.

Use **Records** to search or edit entries. **Export** downloads active records as JSON. **Import** appends validated records from the same workspace, so importing the same export twice creates duplicates.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Local web application, persistence and calculations |
| `project_config.py` | Workspace fields and calculation selection |
| `workspace_ui.py` | Responsive overview, register and import views |
| `sample_data.py` | Illustrative examples for `--seed` |
| `test_app.py` | Automated workflow tests |


## Run tests

```sh
python -m unittest -v
```

## Scope

This is a tested, single-user local application. Example records and scores are illustrative. Users supply their own business assumptions and applicable obligations. The application does not provide multi-user deployment or regulatory certification.
