# Local setup

Run commands from the repository root unless stated otherwise.

## Requirements

- Python 3.10 or newer.
- MySQL server and command-line client.
- Node.js compatible with the Vite version in package-lock.json.
- npm.

The standalone rule-engine example can run without MySQL or Node.js.

## 1. Create a Python environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For serialized scikit-learn models, use the package versions from the
original training environment. The requirements file is not an exact
reproduction lockfile.

## 2. Configure the database connection

Copy the example:

```powershell
Copy-Item mysql_backend/db_config.example.py mysql_backend/db_config.py
```

Set environment variables in each terminal that starts a Python backend:

```powershell
$env:MYSQL_HOST = "127.0.0.1"
$env:MYSQL_PORT = "3306"
$env:MYSQL_DATABASE = "habitatpulse"
$env:MYSQL_USER = "YOUR_LOCAL_DATABASE_USER"
$env:MYSQL_PASSWORD = "YOUR_LOCAL_DATABASE_PASSWORD"
```

Replace placeholders locally. Do not commit actual credentials.

The example configuration does not automatically read an .env file.

## 3. Import the schema

Use a fresh local demonstration database.

Open the MySQL client from the repository root:

```powershell
mysql -u YOUR_LOCAL_DATABASE_USER -p
```

Then run:

```sql
CREATE DATABASE habitatpulse
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE habitatpulse;

SOURCE mysql_backend/schema.sql;
```

If database creation requires an administrator, ask the local administrator
to create the database and grant the development user appropriate access.

Do not import the schema into an existing database containing important data.

## 4. Prepare data and model artifacts

The existing environment importer and mission-data generator expect:

```text
training_outputs/environment_iforest_v01.joblib
```

The model bundle must be compatible with the scripts and include their
expected model, feature and threshold fields.

Review Final.ipynb to establish the training/export workflow and its
dependencies. This setup document does not guarantee that running the
notebook recreates the expected artifact without further configuration.

Some demo scripts also require reference records such as crew members
and habitat modules. Check those prerequisites before executing them.

Inspect available options:

```powershell
python mysql_backend/import_environment_csv.py --help
python mysql_backend/generate_demo_mission_data.py --help
python mysql_backend/generate_demo_health_data.py --help
```

Run generators only against your demonstration database. They write data;
some replace previously generated simulated records.

Do not describe simulated or historical replay records as live telemetry.

## 5. Start the APIs

In one configured Python terminal:

```powershell
python mysql_backend/environment_api.py
```

In another configured Python terminal:

```powershell
python mysql_backend/evidence_api.py
```

Use the Evidence API in mysql_backend, not the similarly named root file.

Check that the HTTP servers respond:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/health
Invoke-RestMethod http://127.0.0.1:8001/api/health
```

Health responses alone do not verify database access or model availability.

## 6. Start the frontend

In a third terminal:

```powershell
cd habitatpulse-web
npm ci
npm run dev -- --host localhost --port 5173 --strictPort
```

Open:

- http://localhost:5173
- http://localhost:5173/ground.html

The APIs currently allow the origin http://localhost:5173.
Using another frontend origin requires matching backend configuration.

## 7. Verify

From the repository root:

```powershell
python scripts/generate_sample_report.py
python -m unittest discover -s tests -v
```

From habitatpulse-web:

```powershell
npm run lint
npm run build
```

Check real API requests and the browser console separately. Passing a
frontend build does not establish database or end-to-end functionality.
