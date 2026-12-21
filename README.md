# NetAudit Pro API starter

A minimal FastAPI backend for a future **Nokia SR OS Classic CLI** configuration auditor.
This starter **does not yet parse SR OS objects or detect unused policies**. Upload analysis currently returns only line counts.

## GitHub Codespaces
1. Create a private GitHub repository and upload this project.
2. Open **Code > Codespaces > Create codespace**.
3. In the Codespaces terminal run:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```
4. Open forwarded port 8000, then visit `/docs` for the interactive API.

## Local Linux / Windows (Python 3.11+)
```bash
python -m venv .venv
# Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e '.[dev]'
uvicorn app.main:app --reload
pytest -q
```

## Docker
```bash
docker compose up --build
```
Visit http://localhost:8000/docs.

## API
- `GET /api/health` returns service health.
- `POST /api/configs/analyze` accepts a UTF-8 `.cfg` or `.txt` file up to 5 MiB and returns basic statistics.

Example:
```bash
curl -F 'file=@example.cfg' http://localhost:8000/api/configs/analyze
```

## Next steps
1. Implement hierarchical SR OS Classic CLI parsing with line numbers.
2. Extract policy, prefix-list, community-list and QoS objects.
3. Build reference/dependency graph and explicit unknown-reference handling.
4. Add fixture-based tests before reporting any unused object.
5. Add persistent storage, authentication, report export and a frontend.

**Security:** Keep real router configurations private. The starter has no authentication; bind Docker to localhost and do not expose it publicly.
