# netbox_mini

A small command-line tool, written in Python on top of SQL, for keeping a network inventory: sites, devices, interfaces, links, IP prefixes and addresses. It is inspired by NetBox.

## Project layout

```
netbox_mini/        Python package (entry point: main.py)
  services/         Application logic
sql/                Schema, views, triggers and seed data
  queries/CRUD      Queries loaded by the application
pyproject.toml      Package metadata and dependencies
.env                Local database settings (do not commit)
```

## Requirements

- Python 3 (see `pyproject.toml` for the supported version)
- A running SQL database server <!-- TODO: name and version -->

## Setup

1. Create a virtual environment and install the project:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   pip install -e .
   ```

2. Create an empty database.

3. Load the SQL files from `sql/` in this order:

   1. `001` script
   2. `002` script
   3. Views
   4. Triggers
   5. Seed data

4. Create a `.env` file with your connection settings.
   <!-- TODO: list the exact variable names the code reads -->

## Usage

```bash
python -m netbox_mini.main
```

Example commands:

| Command | Purpose |
|---|---|
| `site list` | List sites |
| `device provision` | Add a new device |
| `link create` | Connect two interfaces |
| `device set_primary_ip` | Set a device's primary IP |
| `report links` | Show a report of links |

## Known limitations

- `prefix update` is not available. To change a prefix, delete it and create it again.
- There are no automated tests yet.