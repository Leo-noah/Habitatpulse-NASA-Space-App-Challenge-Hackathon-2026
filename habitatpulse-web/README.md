# HabitatPulse frontend

React, TypeScript and Vite interface for the HabitatPulse prototype.

## Development

From this directory:

```bash
npm ci
npm run dev -- --host localhost --port 5173 --strictPort
```

Open:

- http://localhost:5173
- http://localhost:5173/ground.html

## Backend services

Start separately from the repository root:

```bash
python mysql_backend/environment_api.py
python mysql_backend/evidence_api.py
```

Both require local database configuration.

See ../docs/SETUP.md for database, Python and model prerequisites.

## Checks

```bash
npm run lint
npm run build
npm run preview
```

A successful build does not verify backend connectivity.

## API configuration

The backend services use ports 8000 and 8001 and currently allow the
frontend origin http://localhost:5173.

Review API URLs in the frontend source before changing hostnames or ports.
